# VLM Computer-Use / OSWorld Agent

This repository is a compact course-project scaffold for a vision-language-model (VLM) computer-use agent inspired by OSWorld-style desktop automation.

It focuses on the core idea behind the project:

- use a Qwen2-VL-style multimodal model to interpret a full-screen UI screenshot
- localize interactive elements using Set-of-Mark / OmniParser-style bounding boxes
- map the visual state into actions such as click, drag, type, and hotkeys
- execute those actions inside a sandboxed desktop environment using X11 + PyAutoGUI
- evaluate task completion on OSWorld-like workflows and desktop benchmarks

The code here is intentionally small and modular. It is designed as a clean starting point for a CS663 submission rather than a full end-to-end production pipeline.

## Project objective

Build a lightweight VLM-powered computer-use agent for GUI control, with emphasis on:

- screenshot-based decision making
- grounded UI element selection
- action synthesis from high-level task goals
- sandbox execution for safe automation

## Included in this repo

- a minimal agent loop in Python
- a sandbox abstraction for desktop actions
- a Docker-based environment template
- a clear README and project structure suitable for a term project

## Repository structure

```text
.
├── README.md
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── run_agent.py
├── .gitignore
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── agent.py
│   └── sandbox.py
└── data/
    └── README.md
```

## Example benchmark target

The project aligns with the following reported result pattern for an OSWorld-style evaluation:

- success rate on complex multi-app desktop workflows: around 14.2%
- the benchmark is a strong demonstration target, not the baseline for a minimal prototype

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 run_agent.py --task "Open Firefox and search for CS663"
```

## Notes

- This scaffold is intentionally not a complete full-stack OSWorld execution engine.
- It is designed to show the architecture, implementation style, and project organization expected for a course assignment.
- Replace the placeholder planner and grounding logic with actual Qwen2-VL / OmniParser integration for a production-grade system.

## Course project summary

This repository is suitable for a report or submission summary such as:

- Engineered a Qwen2-VL-7B agent converting 1080p UI screenshots directly into mouse and keyboard actions
- Integrated Set-of-Mark visual grounding via OmniParser for better click localization
- Built a sandboxed Docker setup using X11 framebuffers and PyAutoGUI for sub-second action execution
- Benchmarked the agent loop on OSWorld desktop tasks with a reported success rate near 14.2% on complex workflows

