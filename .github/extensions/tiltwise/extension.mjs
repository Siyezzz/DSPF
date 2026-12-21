import { spawn } from "node:child_process";
import { randomUUID } from "node:crypto";
import { lstat, open, readFile, realpath, unlink } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { defineWorkflow, joinSession } from "@microsoft/copilot-sdk/extension";

export const PROJECT_ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..", "..", "..");
export const WORKFLOW_NAME = "tiltwise-deliver";

const RUNS_ROOT = path.join(PROJECT_ROOT, ".tiltwise", "runs");
const CONTROLLER = path.join(PROJECT_ROOT, "src", "tiltwise.py");
const MAX_BYTES = 2 * 1024 * 1024;
const CONTROLLER_TIMEOUT_MS = 60_000;
const MAX_JOBS = 1 + 3 * (1 + 2 * 2);
const ROLES = ["analyst", "writer", "evidence-critic", "controls-critic"];
const STATES = new Set(["working", "ready", "released", "blocked", "paused"]);
const SUCCESS_STATES = new Set(["ready", "released"]);
const FAILED_HOST_STATES = new Set(["error", "halted", "cancelled"]);

class TiltwiseError extends Error {
    constructor(code, message, details = {}) {
        super(message);
        this.code = code;
        this.details = details;
    }
}

function object(value) {
    return value !== null && typeof value === "object" && !Array.isArray(value);
}

function json(value) {
    const text = JSON.stringify(value);
    if (text === undefined || Buffer.byteLength(text) > MAX_BYTES) {
        throw new TiltwiseError("json_limit", "JSON must be serializable and at most two MiB.");
    }
    return text;
}

function errorInfo(error) {
    return {
        code: typeof error?.code === "string" ? error.code : "tiltwise_error",
        message: String(error?.message ?? error).slice(0, 16_384),
        ...(object(error?.details) ? error.details : {}),
        ...(object(error?.data) ? { host_error: error.data } : {}),
    };
}

async function envelope(action) {
    try {
        return json(await action());
    } catch (error) {
        return json({ ok: false, error: errorInfo(error) });
    }
}

function argsObject(args, allowed, required = []) {
    if (!object(args) || Object.keys(args).some((key) => !allowed.includes(key))) {
        throw new TiltwiseError("invalid_args", "Arguments must contain only the declared fields.");
    }
    if (required.some((key) => !(key in args))) {
        throw new TiltwiseError("invalid_args", `Required arguments: ${required.join(", ")}.`);
    }
    return args;
}

function hostRunId(value) {
    if (typeof value !== "string" || !/^[A-Za-z0-9][A-Za-z0-9_.:-]{0,199}$/.test(value)) {
        throw new TiltwiseError("invalid_workflow_run_id", "A native workflow run ID is required.");
    }
    return value;
}

async function approvedRunDirectory(value) {
    if (typeof value !== "string" || !value.trim() || value.includes("\0")) {
        throw new TiltwiseError("invalid_run_dir", "run_dir must identify an existing Tiltwise run.");
    }
    const requested = path.resolve(PROJECT_ROOT, value);
    const relative = path.relative(RUNS_ROOT, requested);
    if (!/^[a-f0-9]{24}$/.test(relative)) {
        throw new TiltwiseError("invalid_run_dir", "run_dir must be a direct identified child of project .tiltwise/runs.");
    }
    for (const directory of [path.join(PROJECT_ROOT, ".tiltwise"), RUNS_ROOT, requested]) {
        const stat = await lstat(directory);
        if (!stat.isDirectory() || stat.isSymbolicLink()) {
            throw new TiltwiseError("redirected_run_dir", "Run directories must be real directories without symbolic links or junctions.");
        }
    }
    const canonical = await realpath(requested);
    const expected = path.join(await realpath(PROJECT_ROOT), ".tiltwise", "runs", relative);
    if (path.relative(expected, canonical) !== "") {
        throw new TiltwiseError("redirected_run_dir", "run_dir resolves outside its approved project location.");
    }
    return requested;
}

async function controller(command, runDir, receipt, signal) {
    if (!["next", "status", "accept"].includes(command) || (command === "accept") !== Boolean(receipt)) {
        throw new TiltwiseError("invalid_controller_command", "Only next, status, and receipt acceptance are supported.");
    }
    await approvedRunDirectory(runDir);
    if (receipt && (path.dirname(receipt) !== runDir || !/^\.tiltwise-return-[a-f0-9-]+\.json$/.test(path.basename(receipt)))) {
        throw new TiltwiseError("invalid_receipt_path", "Receipts must be host-created files directly inside the run directory.");
    }
    const executable = process.env.TILTWISE_PYTHON?.trim() || "python";
    const argv = ["-X", "utf8", CONTROLLER, command, runDir, ...(receipt ? [receipt] : [])];
    return await new Promise((resolve, reject) => {
        const child = spawn(executable, argv, {
            cwd: PROJECT_ROOT,
            shell: false,
            windowsHide: true,
            signal,
            env: { ...process.env, PYTHONUTF8: "1", PYTHONIOENCODING: "utf-8" },
            stdio: ["ignore", "pipe", "pipe"],
        });
        const stdout = [];
        const stderr = [];
        let total = 0;
        let failure;
        const timer = setTimeout(() => {
            failure = new TiltwiseError("controller_timeout", "Tiltwise controller exceeded its sixty-second deadline.");
            child.kill();
        }, CONTROLLER_TIMEOUT_MS);
        const collect = (chunks) => (chunk) => {
            total += chunk.length;
            if (total > MAX_BYTES) {
                failure = new TiltwiseError("controller_output_limit", "Controller output exceeded two MiB.");
                child.kill();
            } else {
                chunks.push(chunk);
            }
        };
        child.stdout.on("data", collect(stdout));
        child.stderr.on("data", collect(stderr));
        child.on("error", (error) => {
            failure ??= new TiltwiseError("controller_spawn_failed", error.message, { executable });
        });
        child.on("close", (code, terminationSignal) => {
            clearTimeout(timer);
            const output = Buffer.concat(stdout).toString("utf8").replace(/^\uFEFF/, "");
            const diagnostic = Buffer.concat(stderr).toString("utf8").slice(0, 16_384);
            if (failure) {
                failure.details = { ...failure.details, stderr: diagnostic };
                reject(failure);
                return;
            }
            if (code !== 0) {
                reject(new TiltwiseError("controller_failed", "Tiltwise controller did not succeed.", {
                    exit_code: code, signal: terminationSignal, stderr: diagnostic,
                }));
                return;
            }
            try {
                const result = JSON.parse(output);
                if (!object(result) || result.error || result.ok === false) {
                    throw new TiltwiseError("controller_invalid_result", "Controller returned an error or a non-object result.", {
                        controller_error: result?.error ?? null, stderr: diagnostic,
                    });
                }
                resolve(result);
            } catch (error) {
                reject(error instanceof TiltwiseError ? error : new TiltwiseError(
                    "controller_invalid_json", "Controller stdout was not one valid JSON object.", { stderr: diagnostic },
                ));
            }
        });
    });
}

function controllerState(result) {
    const state = result.state ?? result.status;
    if (!STATES.has(state)) {
        throw new TiltwiseError("controller_invalid_state", "Controller returned an unknown or missing lifecycle state.");
    }
    if (state === "blocked" || state === "paused") {
        throw new TiltwiseError(`controller_${state}`, `Controller is ${state}; inspect the run before continuing.`, { state });
    }
    return state;
}

function validateJob(job, runDir) {
    if (!object(job) || job.run_id !== path.basename(runDir) || !/^[a-f0-9]{24}$/.test(job.job_id ?? "")) {
        throw new TiltwiseError("invalid_job", "Job identity does not match the approved run.");
    }
    if (!ROLES.includes(job.role) || typeof job.prompt !== "string" || !job.prompt.trim() || !object(job.schema)) {
        throw new TiltwiseError("invalid_job", "Job must contain a known role, complete prompt, and output schema.");
    }
    if (!/^[a-f0-9]{64}$/.test(job.evidence_sha256 ?? "") || !/^(?:[a-f0-9]{64})?$/.test(job.candidate_sha256 ?? "invalid")) {
        throw new TiltwiseError("invalid_job", "Job evidence and candidate digests are invalid.");
    }
    json(job);
    return job;
}

async function acceptReceipt(runDir, receipt, signal) {
    await approvedRunDirectory(runDir);
    const filename = path.join(runDir, `.tiltwise-return-${randomUUID()}.json`);
    let file;
    let created = false;
    try {
        file = await open(filename, "wx", 0o600);
        created = true;
        await file.writeFile(json(receipt), "utf8");
        await file.sync();
        await file.close();
        file = undefined;
        return await controller("accept", runDir, filename, signal);
    } finally {
        if (file) await file.close();
        if (created) await unlink(filename);
    }
}

function completedResult(runDir, state) {
    return {
        ok: true,
        run_dir: runDir,
        run_id: state.run_id,
        state: state.status,
        evidence_sha256: state.evidence_sha256,
        candidate_sha256: state.candidate_sha256,
        candidate_version: state.candidate_version,
        review_round: state.review_round,
        accepted_jobs: Object.keys(state.receipts ?? {}).length,
        owner_release_required: state.status === "ready",
    };
}

async function roleDefinition(role) {
    const filename = path.join(PROJECT_ROOT, ".github", "agents", `tiltwise-${role}.agent.md`);
    const content = await readFile(filename, "utf8");
    if (Buffer.byteLength(content) > MAX_BYTES) {
        throw new TiltwiseError("agent_definition_limit", "Agent definition exceeded two MiB.");
    }
    const match = /^---\r?\n[\s\S]*?\r?\n---\r?\n([\s\S]+)$/.exec(content);
    if (!match) throw new TiltwiseError("invalid_agent_definition", `Missing role instructions for ${role}.`);
    return [role, { name: `tiltwise-${role}`, description: `Tiltwise ${role}`, tools: [], infer: false, prompt: match[1].trim() }];
}

export const deliveryWorkflow = defineWorkflow({
    meta: {
        name: WORKFLOW_NAME,
        description: "Produce an evidence-bound portfolio brief with independent review and durable recovery; stop for owner release.",
        phases: [{ title: "Evidence" }, { title: "Draft" }, { title: "Independent review" }, { title: "Owner release gate" }],
        argsSchema: {
            type: "object",
            properties: { run_dir: { type: "string" }, pause_after_evidence: { type: "boolean" } },
            required: ["run_dir"],
        },
        limits: { maxTotalSubagents: MAX_JOBS, maxConcurrentSubagents: 1 },
    },
    agents: Object.fromEntries(await Promise.all(ROLES.map(roleDefinition))),
    run: async (ctx) => {
        const args = argsObject(ctx.args, ["run_dir", "pause_after_evidence"], ["run_dir"]);
        if (args.pause_after_evidence !== undefined && typeof args.pause_after_evidence !== "boolean") {
            throw new TiltwiseError("invalid_args", "pause_after_evidence must be a boolean.");
        }
        const runDir = await approvedRunDirectory(args.run_dir);
        for (let dispatch = 0; dispatch <= MAX_JOBS; dispatch += 1) {
            const state = await ctx.step("controller-status-v1", () => controller("status", runDir, undefined, ctx.signal), { volatile: true });
            const stateName = controllerState(state);
            if (state.run_id !== path.basename(runDir)) {
                throw new TiltwiseError("controller_run_mismatch", "Controller status does not match the approved run identity.");
            }
            if (SUCCESS_STATES.has(stateName)) {
                ctx.phase("Owner release gate");
                return completedResult(runDir, state);
            }
            if (args.pause_after_evidence && state.events?.some((event) => event.event === "accepted" && event.detail?.role === "analyst")) {
                await ctx.pause("after-first-analyst-v1");
            }
            if (dispatch === MAX_JOBS) {
                throw new TiltwiseError("controller_job_limit", "Controller exceeded the analyst and three candidate review budgets.");
            }
            const next = await ctx.step("controller-next-v1", () => controller("next", runDir, undefined, ctx.signal), { volatile: true });
            const nextState = controllerState(next);
            if (SUCCESS_STATES.has(nextState)) continue;
            if (next.job === null || next.job === undefined) {
                throw new TiltwiseError("missing_job", "Working controller returned no job.");
            }
            const job = validateJob(next.job, runDir);
            ctx.phase(job.role === "analyst" ? "Evidence" : job.role === "writer" ? "Draft" : "Independent review");
            ctx.log(`Dispatch ${job.job_id}: ${job.role}`);
            const output = await ctx.agent(job.prompt, {
                label: job.job_id,
                schema: job.schema,
                agent: ctx.agents[job.role],
            });
            if (!object(output)) {
                throw new TiltwiseError("agent_failed", "Native agent returned null or a non-object output; the pending job remains recoverable.", {
                    job_id: job.job_id, role: job.role,
                });
            }
            const receipt = {
                run_id: job.run_id,
                job_id: job.job_id,
                role: job.role,
                evidence_sha256: job.evidence_sha256,
                candidate_sha256: job.candidate_sha256,
                output,
                host: { workflow_run_id: ctx.runId, agent_label: job.job_id },
            };
            const accepted = await ctx.step(`controller-accept-v1:${job.job_id}`, () => acceptReceipt(runDir, receipt, ctx.signal), { volatile: true });
            controllerState(accepted);
        }
        throw new TiltwiseError("workflow_incomplete", "Workflow ended without a verified ready or released state.");
    },
});

export const toolDeclarations = [
    {
        name: "tiltwise_run",
        description: "Run tiltwise-deliver for an existing private intake directory. Wait for ready, a durable pause, or an explicit failure; never approve owner release.",
        parameters: {
            type: "object",
            properties: { run_dir: { type: "string" }, pause_after_evidence: { type: "boolean" } },
            required: ["run_dir"],
            additionalProperties: false,
        },
    },
    {
        name: "tiltwise_resume",
        description: "Resume a native Tiltwise workflow by its workflow_run_id. Reuse its journal and fetch the current controller job.",
        parameters: {
            type: "object",
            properties: { workflow_run_id: { type: "string" } },
            required: ["workflow_run_id"],
            additionalProperties: false,
        },
    },
    {
        name: "tiltwise_status",
        description: "Read private controller status and native workflow observations. Without workflow_run_id list recent host runs and show run/resume invocation names.",
        parameters: {
            type: "object",
            properties: { run_dir: { type: "string" }, workflow_run_id: { type: "string" } },
            required: ["run_dir"],
            additionalProperties: false,
        },
    },
];

function workflowOutcome(run) {
    if (!object(run) || typeof run.status !== "string") {
        throw new TiltwiseError("invalid_workflow_result", "Native workflow did not return a lifecycle envelope.");
    }
    if (run.status === "paused") return { ok: true, workflow_run_id: run.runId, state: "paused", workflow: run };
    if (run.status !== "completed" || !object(run.result) || run.result.ok !== true || !SUCCESS_STATES.has(run.result.state)) {
        return { ok: false, workflow_run_id: run.runId, workflow: run, error: {
            code: "workflow_failed", message: "Native workflow did not complete with a verified ready or released result.",
        } };
    }
    return { ok: true, workflow_run_id: run.runId, state: run.result.state, workflow: run };
}

let joinedSession;
let joining;

function sessionApi() {
    if (!joinedSession?.workflow) {
        throw new TiltwiseError("dynamic_workflows_unavailable", "This host has no native workflow API. Load the extension in a workflow-capable session; no simulated agent result is substituted.");
    }
    return joinedSession.workflow;
}

export const toolDefinitions = toolDeclarations.map((declaration) => ({
    ...declaration,
    handler: async (args) => envelope(async () => {
        if (declaration.name === "tiltwise_run") {
            argsObject(args, ["run_dir", "pause_after_evidence"], ["run_dir"]);
            const runDir = await approvedRunDirectory(args.run_dir);
            if (args.pause_after_evidence !== undefined && typeof args.pause_after_evidence !== "boolean") {
                throw new TiltwiseError("invalid_args", "pause_after_evidence must be a boolean.");
            }
            return workflowOutcome(await sessionApi().run(WORKFLOW_NAME, {
                args: { run_dir: runDir, pause_after_evidence: args.pause_after_evidence ?? false },
                notifyOnComplete: true,
                logPhaseNames: true,
            }));
        }
        if (declaration.name === "tiltwise_resume") {
            argsObject(args, ["workflow_run_id"], ["workflow_run_id"]);
            const runId = hostRunId(args.workflow_run_id);
            const detail = await sessionApi().getRunDetail(runId);
            if (detail.workflowName !== WORKFLOW_NAME) {
                throw new TiltwiseError("wrong_workflow", "Only tiltwise-deliver runs can be resumed by this tool.");
            }
            return workflowOutcome(await sessionApi().resume(runId, { notifyOnComplete: true, logPhaseNames: true }));
        }
        argsObject(args, ["run_dir", "workflow_run_id"], ["run_dir"]);
        const runDir = await approvedRunDirectory(args.run_dir);
        const state = await controller("status", runDir);
        const response = {
            ok: !["blocked"].includes(state.status),
            run_dir: runDir,
            controller: state,
            invocation: { workflow: WORKFLOW_NAME, run_tool: "tiltwise_run", resume_tool: "tiltwise_resume", args: { run_dir: runDir } },
        };
        if (!STATES.has(state.status)) {
            throw new TiltwiseError("controller_invalid_state", "Controller status omitted a recognized lifecycle state.");
        }
        try {
            if (args.workflow_run_id !== undefined) {
                const runId = hostRunId(args.workflow_run_id);
                const [run, detail] = await Promise.all([sessionApi().getRun(runId), sessionApi().getRunDetail(runId)]);
                if (!object(run) || !object(detail)) {
                    throw new TiltwiseError("invalid_workflow_result", "Native host returned no workflow observations.");
                }
                response.host = { run, detail };
                response.ok = response.ok && detail.workflowName === WORKFLOW_NAME && !FAILED_HOST_STATES.has(run.status);
            } else {
                response.host = { runs: await sessionApi().listRuns({ limit: 10 }) };
            }
        } catch (error) {
            response.ok = false;
            response.host = { available: false, error: errorInfo(error) };
        }
        if (!response.ok) response.error = { code: "status_requires_attention", message: "Inspect the controller and host observations before continuing." };
        return response;
    }),
}));

export async function load() {
    if (!joining) {
        joining = joinSession({
            workflows: [deliveryWorkflow],
            tools: { definitions: toolDefinitions },
            skills: { directories: [path.join(PROJECT_ROOT, ".github", "skills")] },
        }).then((session) => {
            joinedSession = session;
            return session;
        });
    }
    return await joining;
}

export const session = await load();
