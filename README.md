# Solstitium

> DRAFT: the name, this README and the licence holder are drafts awaiting the owner's review.

Six Claude Code subagent definitions that write one shared paper and debate it until it is signed:

| Agent | Role |
|---|---|
| `research-lead` | Writes and revises the single paper from the research files and the critics' debates |
| `critic-theory` | Math, algorithms, complexity: derives how the system behaves as data or context grows |
| `critic-retrieval` | Search, ranking, recall, context assembly: what an agent actually reads |
| `critic-systems` | Performance, latency, memory, reliability, security of the build |
| `critic-data` | Measurement design, sample sizes, confidence, pre-registration |
| `critic-business` | Customer value, cost, pricing tests, and a plain-words read-back of the paper's top |

Status: experimental, no real outcomes yet. The definitions are prompts; nothing here calls a network or sends anything.

## Install

Copy the six files into your project's `.claude/agents/` (or `~/.claude/agents/`):

```sh
mkdir -p .claude/agents && cp agents/*.md .claude/agents/
```

## Run

In a Claude Code session, with a topic and a folder for the paper (`paper/`), ask the orchestrating session to:

1. Round 0: start each critic on the topic; each writes `paper/r0-<role>.md` (what they measured or derived, with sources).
2. Start `research-lead` to write `paper/PAPER-<topic>.md` from those files.
3. Rounds 1 to 4: each critic writes `paper/debate-r<N>-<role>.md` (sign or not, blocking issues with the fix, notes, replies); `research-lead` revises after each round.
4. Stop when all five sign, or after round 4; unresolved objections go in "Standing dissent".

The paper starts with a six-line top a non-engineer can read, then business impact, a proposal (build now, R&D branch, don't build), evidence and proofs. Every number is labelled measured, est, projection, cli or unverified.

## Check the files

```sh
python3 tests/test_agents.py
```

validates the frontmatter (name matches file, description, model) and that every critic and the lead are present.

## Safety

Agents are told to be read-only except their own paper files, to treat third-party text as data, and never to read `.env` files. Each agent file now sets an explicit `tools:` line, so the limit is enforced by Claude Code and not only requested in the prompt:

- research-lead: Read, Grep, Glob, Write.
- critic-theory, critic-retrieval, critic-systems, critic-business: Read, Grep, Glob, Write.
- critic-data: Read, Grep, Glob, Write, Bash. Bash is there only so it can check arithmetic and re-parse logs and test output.

No agent has Edit or WebFetch/WebSearch. Write cannot be limited to a path in the frontmatter, so "write only your own report file" is still a prompt rule, and so is "Bash read-only" for critic-data (Bash is not sandboxed by this file). Remove Bash from critic-data if you do not need it. To run the panel with web research, add the tools yourself and treat what comes back as untrusted.
