# CUMCM Workflow

Math modeling competition workflow: from problem to paper delivery. Covers CUMCM, 数维杯, and simulation competitions.

## Contents

- **Main Workflow**: Eight-step process (data reconnaissance → scheme design → code delegation → paper writing → format conversion → AI compliance → verification & delivery)
- **CUMCM Format Specs**: Three-line tables, OMML equations, abstract page separation, margin requirements
- **AI Compliance Template**: Declaration format per the 2026 CUMCM AI Tool Usage Regulations
- **Mechanistic Modeling Strategy**: Parameter inversion and sensitivity analysis for ODE/SEIR-type problems
- **Verification Script**: Automated docx format compliance checker

## Installation

Clone this repo and copy `SKILL.md`, `references/`, and `scripts/` into Hermes' skills directory:

```bash
# Assuming Hermes is installed at D:/hermes
cd D:/hermes/skills
git clone https://github.com/Wbk-3029/cumcm-workflow.git research/cumcm-workflow
```

## Quick Start

1. Receive competition problem document and data directory
2. Follow the eight-step workflow in `SKILL.md`
3. Verify deliverables with `scripts/verify_paper.py`
4. Generate AI compliance declaration from `references/ai-tool-declaration.md`

## License

MIT
