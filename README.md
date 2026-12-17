# ClaimBack AI — learning starter

An 8–10 hour terminal-based multi-agent exercise. All records, companies, policies, contacts and outcomes are fictional; no real legal advice or external communication. Monetary amounts are INR. Dates are evaluated against each case's as_of_date, not the current clock.

## Setup
Python 3.11+; create a virtual environment (`python -m venv .venv`), activate it (`.venv\Scripts\activate` on Windows or `source .venv/bin/activate` on Unix), then `python -m pip install -r requirements.txt`. Copy `.env.example` to `.env` and set your own Groq key. Model target: `openai/gpt-oss-120b`. Dependencies are suggested ranges, not a tested lockfile; provider availability and tool/structured-output support should be checked when implementing. API usage is subject to provider limits.

Python files intentionally contain only docstrings and TODOs. There is no runnable application yet.

## Dataset contract
Start from `data/complaints/CB01.json` through `CB08.json`. Each case manifest lists relative document paths under `data/`. JSON invoices, CSV support messages and TXT supporting records are evidence. Policy files contain numbered clauses; cite as `NEX-W01#3`. Cite case documents using their document ID or relative path and relevant record/timestamp. Company and escalation lookup files contain fictional metadata only. Never send emails. Business days are Monday–Friday excluding the trigger day, ignoring holidays in this simulation.

`tests/test_cases.json` contains evaluator-only expectations. Never expose it to agent tools or prompts. The absence of a record is uncertainty, not evidence that a claim is false.

## Intended flow
START → supervisor → evidence or policy worker → supervisor (repeat as needed) → strategy → writer → critic → writer (bounded revisions) or human approval → export → END. Human rejection stops; change requests return to writer, followed by critique and fresh approval. Supervisor may delegate strategy and receive its findings before writing. Budget exhaustion must stop safely or surface an explicitly incomplete investigation; never bypass critic or approval. Suggested budgets: 6 delegations, 2 critic revisions, 2 human change requests. Maintain distinct counters. Reject no-progress loops. Checkpoint by unique thread ID. Approval must match the current draft; no approved artifact on reject or exhaustion.

## Folders
Root: configuration, schemas, state, graph, CLI. agents/: investigation and writing nodes. tools/: restricted local reads and exports. nodes/: approval and export. data/: fictional evidence. tests/: evaluation only. outputs/: generated artifacts.

Follow TASKS.txt in sequence. Write tests as you implement. Do not use the expected findings as input to agents.
