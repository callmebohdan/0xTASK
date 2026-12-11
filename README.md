# 0xTASK

0xTASK is a general-purpose Agent Skill for everyday, non-software work: research, fact-checking, analysis, planning, organizing, and writing. Use 0xSDLC for software-engineering workflows.

## Use

Invoke it explicitly when useful:

- Codex: $0xtask followed by your request
- Claude Code: /0xtask followed by your request

You can ask for quick or thorough handling. Some clients may also select the skill automatically.

The visible brand is 0xTASK. The lowercase skill identifier and command names follow the shared [Agent Skills specification](https://agentskills.io/specification).

## Install

Requires Python 3.9 or later. From this repository, run:

- First install or install to empty skill directories: python install.py
- Update existing copies: python install.py --upgrade

The installer targets the current user's Codex, Claude Code, and shared Agent Skills directories. It refuses to replace a different existing SKILL.md unless --upgrade is supplied. Upgrade replaces only SKILL.md and preserves other files.

## Behavior cases

evals/behavior-cases.md contains manual evaluation prompts and expected observable behavior. It is a specification, not an automated test suite.
