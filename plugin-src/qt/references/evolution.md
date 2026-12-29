# Governed evolution

This is an experimental capture-and-retain subsystem. It captures an explicitly named project run and its verified state, trace, and linked artifacts. Captures retain the run identity, package version, state revision, and artifact hashes. A project controller lock blocks capture. A proposal may change up to three Markdown or text files under `skills/`, `scripts/`, `runtime/`, `agents/`, or `references/`.

Each plan preregisters development, reserved, and regression cases, acceptance criteria, execution conditions, and a rollback condition. Baseline and candidate package copies are frozen for later integration. This subsystem does not execute regression suites or native model jobs. Receipt recording, independent review, adoption, rollback, and interrupted-install repair are disabled until host.corroborate evidence verification, distinct reviewer attestation, and a verified cross-platform package transaction are implemented. Receipt-shaped data alone is not evidence.

The only enabled owner action is retain, with explicit owner identity and rationale. No model improvement is claimed. Adoption, rollback, version changes, package installation, and repair must remain unavailable until the evidence and transaction prerequisites above are met. A native host run could not be verified in this environment because the sandbox denied access to host configuration.

## Runtime interface

`Evolution(home, package)` creates an engine scoped to the supplied host home and active package. `capture(plan_path)` freezes a preregistered proposal and explicitly linked project evidence. `bind(directory, workflow_run_id)` binds one host workflow identifier. `evaluate(directory)` reports that execution evidence is unavailable and does not claim eligibility. `record`, `review`, `rollback`, and `repair_install` raise clear errors until their verification and transaction contracts exist. `decision` and `decide` permit retain only. `status(directory)` verifies captured package and artifact integrity.

The CLI routes `evo capture`, `evaluate`, `record`, `review`, `decision`, `rollback`, `repair-install`, and `status` to these methods. Host delegation and actual model execution remain unimplemented.
