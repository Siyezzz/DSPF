import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { cp, mkdir, mkdtemp, readFile, rm, writeFile } from "node:fs/promises";
import { registerHooks } from "node:module";
import os from "node:os";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import test from "node:test";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const python = process.env.TILTWISE_PYTHON || "python";
const sdk = `export const defineWorkflow = (value) => value;
export const joinSession = async (options) => {
    if (options.skills?.directories) throw new Error("Session option 'skills.directories' is not available to extension connections.");
    globalThis.qtContractHost.registration = options;
    return globalThis.qtContractHost.session;
};`;
const hook = registerHooks({ resolve(specifier, context, nextResolve) {
    return specifier === "@microsoft/copilot-sdk/extension" ? { url: `data:text/javascript,${encodeURIComponent(sdk)}`, shortCircuit: true } : nextResolve(specifier, context);
} });

test("QT adapter contracts with a constructed fake host and real Python controller", async (t) => {
    const temporary = await mkdtemp(path.join(os.tmpdir(), "tiltwise-qt-contract-"));
    const logs = [];
    const observations = [];
    const runs = new Map();
    const fake = { session: { log: async (message, options) => logs.push({ message: JSON.parse(message), options }), workflow: {} } };
    globalThis.qtContractHost = fake;
    t.after(async () => { hook.deregister(); delete globalThis.qtContractHost; await rm(temporary, { recursive: true, force: true }); });
    for (const name of ["company.json", "src", ".github"]) await cp(path.join(root, name), path.join(temporary, name), { recursive: true });
    await cp(path.join(root, "tests", "fixtures", "portfolios.csv"), path.join(temporary, "input.csv"));
    const module = await import(pathToFileURL(path.join(temporary, ".github", "extensions", "tiltwise", "extension.mjs")).href);
    const call = async (name, args) => JSON.parse(await module.toolDefinitions.find((item) => item.name === name).handler(args));
    const controller = (...args) => JSON.parse(execFileSync(python, ["-X", "utf8", path.join(temporary, "src", "tiltwise.py"), ...args], { encoding: "utf8" }));
    const columns = (await readFile(path.join(temporary, "input.csv"), "utf8")).split(/\r?\n/)[0].split(",").slice(1);
    const weights = (values) => Object.fromEntries(columns.map((column, index) => [column, values[index]]));
    const request = { source: "input.csv", month: "2020-02", units: "percent", source_label: "Constructed Node adapter fixture", source_url: "https://example.invalid/synthetic", retrieved_at: "2020-03-01", horizons: [1, 3, 12], scenarios: [], portfolio: weights(["1", "0", "0", "0", "0", "0"]), benchmark: weights(["0", "1", "0", "0", "0", "0"]) };
    await writeFile(path.join(temporary, "request.json"), JSON.stringify(request));
    let failFirst = true;
    let pauseFirst = false;
    let terminalWriter;
    let cache;
    const execute = async (name, args, identity) => {
        const workflow = fake.registration.workflows.find((item) => item.meta.name === name);
        const memo = cache ?? new Map();
        const cancellation = new AbortController();
        const context = {
            args, runId: identity, agents: workflow.agents, signal: cancellation.signal,
            phase() {}, log(message) { logs.push({ diagnostic: message }); },
            step: async (key, producer, options) => {
                if (options?.volatile || !memo.has(key)) {
                    const value = await producer();
                    if (!options?.volatile) memo.set(key, value);
                    return value;
                }
                return memo.get(key);
            },
            pause: async () => { if (pauseFirst) { pauseFirst = false; throw new Error("constructed-host-pause"); } },
            agent: async (prompt, options) => {
                observations.push({ prompt, options, workflow: name });
                assert.ok(options.timeoutSeconds > 0 && options.timeoutSeconds <= 600);
                if (failFirst && name === module.WORKFLOW_NAME) { failFirst = false; return null; }
                if (name === module.EVOLUTION_WORKFLOW_NAME) {
                    if (options.agent.name === "tiltwise-improvement-evaluator") return { recommendation: "retain", findings: [], limitations: ["Constructed fake-host outputs do not establish model improvement."] };
                    return { summary: "Constructed comparison", focus_metrics: ["portfolio.monthly_return"], limitations: ["Synthetic controller fixture."] };
                }
                if (terminalWriter && options.agent.name === "tiltwise-writer") {
                    const statePath = path.join(args.run_dir, "state.json");
                    const state = JSON.parse(await readFile(statePath, "utf8"));
                    if (terminalWriter === "expired") {
                        state.qt.deadline_at = new Date(Date.now() - 1000).toISOString();
                        await writeFile(statePath, JSON.stringify(state));
                    }
                    cancellation.abort();
                    throw new Error("constructed-host-terminal-error");
                }
                const payload = JSON.parse(prompt.slice(prompt.lastIndexOf("\n") + 1));
                if (options.agent.name === "tiltwise-analyst") return { summary: "Constructed analysis", focus_metrics: ["portfolio.monthly_return"], limitations: ["Synthetic fixture."] };
                if (options.agent.name === "tiltwise-writer") return { title: "Constructed brief", summary: "Compare supplied allocations.", claims: payload.required_claim_ids.map((key) => ({ metric_id: key, value: payload.evidence.metrics[key].value, interpretation: "Calculated comparison." })), risks: ["Synthetic fixture, not investment evidence."], meeting_questions: ["Are these assumptions appropriate?"] };
                return { verdict: "pass", findings: [] };
            },
        };
        runs.set(identity, { workflowName: name, args, memo });
        try {
            return { status: "completed", runId: identity, result: await workflow.run(context) };
        } catch (error) {
            if (error.message === "constructed-host-pause") return { status: "paused", runId: identity };
            if (error.message === "constructed-host-terminal-error") return { status: "error", runId: identity, error: "Constructed host timeout", failure: { type: "workflow_limit_reached", kind: "timeoutSeconds", value: 3600 } };
            throw error;
        }
    };
    fake.session.workflow.run = async (name, options) => execute(name, options.args, `constructed-fake-host-${runs.size + 1}`);
    fake.session.workflow.getRunDetail = async (identity) => runs.get(identity);
    fake.session.workflow.resume = async (identity) => {
        const saved = runs.get(identity);
        cache = saved.memo;
        try { return await execute(saved.workflowName, saved.args, identity); } finally { cache = undefined; }
    };
    fake.session.workflow.cancel = async (identity) => ({ status: "cancelled", runId: identity });

    await t.test("registration, slash JSON validation and exact selector gates", async () => {
        assert.deepEqual(fake.registration.commands.map((item) => item.name), ["qt:start", "qt:evo"]);
        assert.equal(fake.registration.workflows.length, 2);
        assert.equal((await call("qt_start", { request_file: "request.json", run_dir: "bad" })).ok, false);
        await fake.registration.commands[0].handler({ args: "not JSON" });
        assert.equal(logs.at(-1).message.error.code, "invalid_command_json");
        assert.equal(logs.at(-1).options.level, "error");
    });
    await t.test("default Windows interpreter uses the explicit verified runtime launcher", async () => {
        if (process.platform !== "win32") return;
        const configured = process.env.TILTWISE_PYTHON;
        delete process.env.TILTWISE_PYTHON;
        try {
            const filename = path.join(temporary, "launcher.json");
            await writeFile(filename, JSON.stringify({ ...request, source_label: "Constructed Python launcher probe" }));
            const created = controller("qt-start", filename);
            const cancelled = await call("qt_cancel", { run_dir: created.run_dir, reason: "Complete interpreter contract check" });
            assert.equal(cancelled.ok, true);
            assert.equal(controller("status", created.run_dir).status, "cancelled");
        } finally {
            if (configured !== undefined) process.env.TILTWISE_PYTHON = configured;
        }
    });
    let research;
    await t.test("failed model return creates a new attempt label and stops at ready", async () => {
        research = await call("qt_start", { request_file: "request.json" });
        assert.equal(research.ok, true);
        assert.equal(research.state, "ready");
        const directory = research.workflow.result.run_dir;
        const state = controller("status", directory);
        assert.equal(Object.values(state.qt.attempts).filter((item) => item.outcome === "failed").length, 1);
        assert.equal(Object.values(state.qt.attempts).filter((item) => item.outcome === "accepted").length, 6);
        assert.equal(state.status, "ready");
        assert.notEqual(observations[0].options.label, observations[1].options.label);
        assert.equal(observations[0].options.label.split(":")[0], observations[1].options.label.split(":")[0]);
        const before = observations.length;
        const duplicate = await call("qt_start", { run_dir: directory });
        assert.equal(duplicate.state, "ready");
        assert.equal(observations.length, before);
    });
    let paused;
    await t.test("native pause resumes the same durable controller and cancellation is terminal", async () => {
        await writeFile(path.join(temporary, "pause.json"), JSON.stringify({ ...request, month: "2020-01" }));
        pauseFirst = true;
        paused = await call("qt_start", { request_file: "pause.json", pause_after_evidence: true });
        assert.equal(paused.state, "paused");
        const resumed = await call("qt_start", { workflow_run_id: paused.workflow_run_id });
        assert.equal(resumed.state, "ready");
        const directory = resumed.workflow.result.run_dir;
        const wrong = await call("qt_cancel", { run_dir: directory, workflow_run_id: research.workflow_run_id, reason: "Wrong identity" });
        assert.equal(wrong.ok, false);
        const cancelled = await call("qt_cancel", { run_dir: directory, reason: "Constructed owner stopped this case" });
        assert.equal(cancelled.ok, true);
        assert.equal(controller("status", directory).status, "cancelled");
        assert.equal((await call("qt_start", { run_dir: directory })).error.code, "controller_cancelled");
    });
    await t.test("terminal native failure records its own active attempt and preserves the return identity", async () => {
        await writeFile(path.join(temporary, "terminal.json"), JSON.stringify({ ...request, source_label: "Constructed early terminal failure" }));
        terminalWriter = "early";
        let failed;
        try { failed = await call("qt_start", { request_file: "terminal.json" }); } finally { terminalWriter = undefined; }
        const directory = runs.get(failed.workflow_run_id).args.run_dir;
        const state = JSON.parse(await readFile(path.join(directory, "state.json"), "utf8"));
        assert.equal(failed.run_dir, directory);
        assert.equal(failed.run_id, state.run_id);
        assert.equal(failed.ok, false);
        assert.equal(failed.error.code, "workflow_failed");
        assert.equal(failed.workflow.failure.type, "workflow_limit_reached");
        assert.equal(failed.controller.status, "working");
        assert.equal(state.qt.active_attempt, null);
        assert.equal(Object.keys(state.receipts).length, 1);
        assert.equal(Object.values(state.qt.attempts).find((item) => item.role === "writer").outcome, "failed");
        assert.equal(state.pending.role, "writer");
        assert.equal(state.candidate_version, 0);
    });
    await t.test("native timeout reconciles elapsed exhaustion before returning and prevents redispatch", async () => {
        await writeFile(path.join(temporary, "expired.json"), JSON.stringify({ ...request, source_label: "Constructed elapsed exhaustion" }));
        const created = controller("qt-start", path.join(temporary, "expired.json"));
        terminalWriter = "expired";
        let failed;
        try { failed = await call("tiltwise_run", { run_dir: created.run_dir }); } finally { terminalWriter = undefined; }
        const directory = runs.get(failed.workflow_run_id).args.run_dir;
        const state = JSON.parse(await readFile(path.join(directory, "state.json"), "utf8"));
        assert.equal(failed.run_dir, directory);
        assert.equal(failed.ok, false);
        assert.equal(failed.controller.status, "blocked");
        assert.equal(state.status, "blocked");
        assert.equal(state.qt.active_attempt, null);
        assert.equal(state.qt.stop_reason, "total_elapsed_exhausted");
        assert.equal(Object.values(state.qt.attempts).find((item) => item.role === "writer").outcome, "total_deadline");
        assert.equal(state.events.at(-1).event, "total_elapsed_exhausted");
        const before = observations.length;
        assert.equal((await call("qt_start", { run_dir: directory })).error.code, "controller_blocked");
        assert.equal(observations.length, before);
        assert.deepEqual(JSON.parse(await readFile(path.join(directory, "state.json"), "utf8")), state);
    });
    await t.test("matched Evo runs frozen prompts, records all sides and independently recommends retention", async () => {
        const caseRuns = [];
        for (const [index, month] of ["2020-01", "2020-02", "2020-02"].entries()) {
            const filename = path.join(temporary, `case-${index}.json`);
            await writeFile(filename, JSON.stringify({ ...request, month, ...(index === 2 ? { portfolio: weights(["0.5", "0.5", "0", "0", "0", "0"]) } : {}) }));
            caseRuns.push(controller("intake", filename).run_dir);
        }
        const proposal = path.join(temporary, "proposal");
        await mkdir(proposal);
        for (const name of ["company.json", "src", ".github"]) await cp(path.join(temporary, name), path.join(proposal, name), { recursive: true });
        const skill = path.join(proposal, ".github", "skills", "evidence-integrity", "SKILL.md");
        await writeFile(skill, `${await readFile(skill, "utf8")}\nState the observation month explicitly.\n`);
        const plan = { issue: "Constructed adapter comparison", hypothesis: "Clarify observation month", change: "One instruction", proposal_root: proposal, proposer_context_id: "constructed-proposer", rollback_condition: "Any regression", signals: [{ run_dir: caseRuns[0], observation: "Constructed fixture, not actual model evidence" }], cases: ["development", "reserved", "regression"].map((split, index) => ({ case_id: split, split, run_dir: caseRuns[index], role: "analyst" })), criteria: { minimum_improved_cases: 1, maximum_elapsed_ratio: 1000 }, conditions: { model_policy: "same-host-default", task_wait_seconds: 60 } };
        await writeFile(path.join(temporary, "plan.json"), JSON.stringify(plan));
        const captured = await call("qt_evo", { action: "capture", plan_file: "plan.json" });
        assert.equal(captured.ok, true);
        const directory = captured.evolution.evolution_dir;
        const outcome = await call("qt_evo", { action: "evaluate", evolution_dir: directory });
        assert.equal(outcome.ok, true);
        assert.equal(outcome.workflow.result.state, "reviewed");
        const state = await call("qt_evo", { action: "status", evolution_dir: directory });
        assert.equal(Object.keys(state.evolution.records).length, 6);
        assert.equal(state.evolution.review.output.recommendation, "retain");
        const candidate = observations.find((item) => item.prompt.includes("State the observation month explicitly."));
        assert.ok(candidate);
        assert.equal((await call("qt_evo", { action: "adopt", evolution_dir: directory, owner: "Constructed owner", reason: "Must not pass" })).ok, false);
        assert.equal((await call("qt_evo", { action: "retain", evolution_dir: directory, owner: "Constructed owner", reason: "No measured improvement" })).evolution.status, "retained");
        await fake.registration.commands[1].handler({ args: JSON.stringify({ action: "status", evolution_dir: directory }) });
        assert.equal(logs.at(-1).message.ok, true);
    });
});
