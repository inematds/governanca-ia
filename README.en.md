# governanca-ia — governance for AI systems and agents in 3 levels

[![governanca-ia](guia/assets/banner-en.jpg)](https://inematds.github.io/governanca-ia/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Today, your agent can send, publish, pay, or delete without anyone having made that decision. With this kit, it acts on its own only within the limits someone has set, and it can prove what it did. This method works for any company and any tool (Claude, Codex, open models, n8n, or whatever you use) and has three parts:

- **Basic:** an agent inventory with owners, the **R1–R5 risk scale** tracked separately from the AL1–AL6 autonomy level, a policy form, acceptance criteria, logging, and a kill switch.
- **Advanced:** regression evals (each failure becomes a test, and a new version is promoted only if it introduces no regressions), an evidence ledger, isolation across projects and customers, and value measured at 30, 60, and 90 days.
- **Global enterprise:** an AI management system (NIST AI RMF, ISO/IEC 42001), a map of laws by country (AI Act, LGPD, PL 2338, US, China, UK), agent risks (OWASP), a portfolio of interchangeable models, data residency, and incident response.

The kit runs on Python 3 with no dependencies or internet access. The guide is available in Portuguese, English, and Spanish. The kit can also display the risk scale, risk classification, matrix, isolation checklist, and maturity assessment in English and Spanish. The other commands respond in Portuguese.

## 📖 User guide

Full guide: **https://inematds.github.io/governanca-ia/guia/en/**

🎬 Video: https://www.youtube.com/watch?v=Pqq6Ec6VAlU

🎬 Video: https://www.youtube.com/watch?v=5Aln8R7CsEA

Build from scratch: [PT](PLAYBOOK.md) · [EN](PLAYBOOK.en.md) · [ES](PLAYBOOK.es.md)

## Prompt to paste into your AI

```text
Use the governanca-ia kit (https://github.com/inematds/governanca-ia) to govern my company's agents and automations. First, ask me which agents we have, what each one does, who owns it on the business side, and which tools it calls. Then: (1) classify each action on the R1–R5 scale (R1 reading, R2 generating locally, R3 changing a system, R4 publishing/sending/handling customer data, R5 payments/deletion/irreversible actions) and use each agent's AL1–AL6 autonomy level to tell me what it can do on its own and what it must prepare and request approval for (R5 always requires approval); (2) fill out one policy form per agent using the format in modelos/politica-agente.json; (3) tell me my current level (Basic, Advanced, or Global enterprise) and the next 3 actions. If you can run programs here, download the kit and check with: python3 -m kit politica <form.json> and python3 -m kit maturidade. My company is:
```

## The 3 parts

| Part | Who it's for | Document | Commands |
|---|---|---|---|
| 1. Basic | 1 to 20 agents, one team | [docs/01-basico.md](docs/01-basico.md) | `regua`, `risco`, `matriz`, `politica`, `maturidade` |
| 2. Advanced | dozens of agents, multiple customers | [docs/02-avancado.md](docs/02-avancado.md) | `evals`, `evidencias`, `isolamento`, `valor` |
| 3. Global enterprise | multiple countries, vendors, and laws | [docs/03-enterprise-global.md](docs/03-enterprise-global.md) | `jurisdicao` |

## The risk scale

| Risk | Example | Minimum control |
|---|---|---|
| R1 | search, read a public document | run autonomously and log the action |
| R2 | generate a draft or local file | run the action and verify it automatically |
| R3 | change code, configuration, or a database | run tests first and have a rollback plan ready |
| R4 | publish, send externally, handle customer data | specific permission, dedicated credentials, evidence |
| R5 | pay, delete, take an irreversible action | prior approval from a named person every time |

An AL5 agent can run autonomously and still be authorized only for R1 and R2. Autonomy describes how much work it can do without you. Risk describes what can go wrong.

## Commands

| command | what it does |
|---|---|
| `regua` | displays the R1–R5 scale and the control for each risk level. Supports `--lingua en/es` |
| `risco "<action>" [--al N]` | classifies the action and tells you whether the agent can run it, run and verify it, or prepare it and ask for approval |
| `matriz` | displays the AL1–AL6 × R1–R5 table. Use `--tem-evals --tem-reversao --permissao` to see what each control allows |
| `politica <form.json>` | checks an agent's policy form, scores it from 0–10, and lists what's missing |
| `evals rodar` / `evals portao` | runs the eval suite and decides whether the new version can be promoted (zero critical failures, zero regressions, and the target met) |
| `evidencias add` / `conferir` | maintains a hash-chained evidence ledger and flags unvalidated deliverables and tampered entries |
| `isolamento` | flags unauthorized access across projects and shared credentials. Supports `--checklist` |
| `valor <file.json>` | compares the baseline with results at 30/60/90 days for hours saved, cost per accepted deliverable, errors, and ROI |
| `maturidade` | asks 15 questions to identify your level (Basic, Advanced, Global enterprise) and your next 3 actions |
| `jurisdicao --paises UE,BR,EUA` | maps laws and standards by country, with sources and the date checked. Supports `--normas` |

## The process from start to finish

🧠 = you · ⚙️ = kit script (no AI, no internet) · 🤖 = AI working on your behalf

| # | Step | Command / what happens | Who |
|---|---|---|---|
| 1 | Download the kit | `git clone https://github.com/inematds/governanca-ia && cd governanca-ia` | 🧠 or 🤖 |
| 2 | Run the tests | `python3 -m unittest discover -s tests -t .` → `Ran 31 tests … OK` | ⚙️ |
| 3 | Assess your current level | `python3 -m kit maturidade` (15 yes/no questions) | 🧠 + ⚙️ |
| 4 | Build the inventory | one row per agent with what it does, its business owner, its AL, and its tools | 🧠 or 🤖 |
| 5 | Classify the actions | `python3 -m kit risco "<action>" --al <N>` for each tool | ⚙️ |
| 6 | Complete the policy form | copy `modelos/politica-agente.json`, fill it out, and run `python3 -m kit politica <form>` until it passes | 🧠 + ⚙️ |
| 7 | Build the eval suite | turn each failure into a case in `casos.json` and run `python3 -m kit evals portao` with every change | 🧠 + ⚙️ |
| 8 | Keep an evidence ledger | run `python3 -m kit evidencias add …` at each step and `conferir` before delivery | ⚙️ |
| 9 | Check isolation | export the access log and run `python3 -m kit isolamento --registro …` | ⚙️ |
| 10 | Measure value | establish a baseline first and run `python3 -m kit valor` at 30, 60, and 90 days | 🧠 + ⚙️ |
| 11 | Map applicable laws (enterprise) | run `python3 -m kit jurisdicao --paises <countries you operate in> --normas` and check the sources | 🧠 |
| 12 | Review | each quarter, review the inventory, risk scale, evals, and metrics, then run `maturidade` again | 🧠 |

## Contents

| path | contents |
|---|---|
| `kit/` | the program (Python 3, no dependencies) |
| `kit/dados/jurisdicoes.json` | the map of laws and standards, with sources and the date checked |
| `docs/` | the 3 parts (Basic, Advanced, Global enterprise) |
| `modelos/politica-agente.json` | a policy form to copy |
| `exemplos/atlas/` | a fictional company with good and bad policies, 12 eval cases, two versions, evidence, access logs, and value metrics |
| `PLAYBOOK.en.md` | from an empty folder to your first agent under governance |

## Notes

- The map of laws is a starting point for research based on sources checked on 20/12/2026. Check the source and date, and seek legal advice for legal decisions.
- Atlas and the example figures are fictional. The kit calculates ROI using your inputs and assumptions.
- The AL1–AL5 autonomy scale comes from the [Autonomy Levels](https://inematds.github.io/niveis-autonomia/guia/) kit. AL6 comes from [AL6 Control](https://github.com/inematds/controle-al6).

## Tests

```bash
python3 -m unittest discover -s tests -t .
```

Free projects and courses: https://inema.club · MIT License.