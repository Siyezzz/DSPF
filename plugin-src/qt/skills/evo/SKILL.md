---
name: evo
description: Capture project evidence and govern one evaluated QT plugin evolution round from the Kimi Code home.
---

# QT system evolution

## Scope and authority

Run Evo from the Kimi Code home, not from a research project directory. Require explicit project paths and user-provided feedback. Evo may propose changes only within the documented editable surface. It cannot change delivery acceptance criteria, held-out evaluation ground truth, permission boundaries, or human approval authority. Human approval is required for adoption or release. Do not deploy trading or make capital-allocation decisions.

## Implemented behavior

`runtime/evolution.py` is present. Its current implementation is deliberately experimental and capture-and-retain only.

- `capture` freezes explicit project run state, trace, verified artifact hashes, package identities, and a preregistered plan. It rejects an active project controller lock, validates linked artifact hashes, and accepts at most three changed files, all Markdown or text, in the allowed editable surface.
- `evaluate` returns `eligible: false` with the reason that native host execution and independent evidence verification are unavailable. It creates no execution jobs and runs no tests, models, or candidate comparisons.
- `record`, `review_job`, and `review` raise `QTError` and are disabled until native evidence verification and distinct reviewer attestation are implemented.
- `decision` permits `retain`. Adoption and rollback raise `QTError` pending verified host evidence and a cross-platform package transaction. `rollback` and `repair-install` are disabled.
- `status` reports capture status and the ineligible comparison state. A capture or a `retained` decision does not mean candidate evaluation, independent review, adoption, installation, or rollback occurred.

Run Evo from the Kimi Code home, not from a research project. Use only explicit project paths and feedback, and keep credentials, machine configuration, session data, and unrelated files out of proposals and evidence. Do not claim any native execution or evaluation result based on the planned cases or generated jobs.

## Forward sequence that remains unimplemented

The intended governed flow is capture, native baseline/candidate execution on preregistered development, reserved, and regression cases, independent host-corroborated evidence recording, fresh independent review, human decision, transactional adoption or retention, and verified rollback/repair. Most of this sequence is not operational. Do not invoke disabled actions as if they can progress the workflow. Do not substitute LLM prose, local simulation, or fabricated receipts for native execution evidence. Keep the active package unchanged unless a separately implemented and verified transaction is available. Describe future steps as requirements, never as completed behavior.

Do not edit Evo state directly. Distinguish captured evidence, proposal contents, actual fresh test output, review, human decision, and installed package state in every summary.
