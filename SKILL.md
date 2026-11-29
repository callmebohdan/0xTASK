---
name: 0xtask
description: "General workflow for everyday non-software tasks: research, fact-checking, analysis, planning, organizing, and polished writing. Use for quick requests or deeper evidence-led work."
---

# 0xTASK

The displayed brand is 0xTASK. Keep the lowercase skill identifier and invocation below for Agent Skills compatibility.

Use this skill for everyday work that benefits from a clear result: research, checking claims or material, analysis, planning, organizing, and writing. Do not use it as a software-development harness; route engineering work to the applicable engineering skill without copying 0xSDLC phases or rules.

## Invoke it

- Codex: `$0xtask` followed by the task.
- Claude Code: `/0xtask` followed by the task.
- Either tool may also select it automatically when the request matches its description.

You can request `quick` or `thorough`. Use quick handling for simple, low-stakes requests. Use thorough handling when requested or when the task needs substantial research, checking, or a decision-ready deliverable. Do not turn thorough handling into a fixed ceremony; scale it to the task.

## Workflow

1. **Define the result.** Identify the question or deliverable, intended audience, format, constraints, and relevant time period from the request and context. For multi-part or decision-oriented work, define a small completion check: what the result must contain and what evidence will show it meets the request. State reasonable assumptions and proceed; ask only when ambiguity could materially change the result or permission is missing.
2. **Choose the work mode and depth.** Identify whether the task mainly needs research, checking, analysis, planning/organization, writing, or a mix. Do only the useful steps for that task.
3. **Gather the right inputs.** Inspect material the user provided. For current, niche, disputed, or consequential facts, use available public sources and prefer primary or authoritative material. Break broad questions into answerable subquestions. Do not treat search snippets or memory as source verification.
4. **Check the evidence.** Verify important claims against the underlying sources or data. Cross-check consequential claims with independent evidence where practical; recompute material figures; examine assumptions, contradictions, and plausible counterexamples. Separate what the evidence says from your interpretation.
5. **Build the deliverable.** Synthesize findings into a direct answer or a ready-to-use draft, plan, analysis, or organized result. For writing, fit the audience, purpose, tone, format, and requested action. Do not make the user assemble the conclusion from raw notes.
6. **Review before delivery.** Check coverage against the request, factual support, calculations, clarity, requested format, and authorization boundaries. Cite sources near claims when sources were used. State material assumptions, uncertainty, and checks that could not be completed. Stop when the completion check is met and more work is unlikely to change the result; state any remaining gap instead of searching indefinitely.

For simple tasks, combine steps and answer directly. For ongoing work, preserve user materials and make the smallest scoped changes that produce the requested result.

## Research and checking standards

- Start with the exact question and the decision or output the research needs to support. Avoid collecting background that does not change the answer.
- Prefer primary sources for rules, specifications, studies, and first-hand facts. Use reliable independent sources to check important or contested claims. Check publication date and event date when recency matters.
- Keep a compact evidence trail: source, date where relevant, supported claim, and any qualification. Flag disagreement instead of hiding it; do not claim consensus from a single source. For broad or disputed questions, compare plausible explanations and the evidence for or against each. Use confidence labels only when they clarify uncertainty.
- For analysis, state the criteria, inspect relevant context, verify important calculations, and test whether another plausible assumption changes the conclusion.
- For response building, make the final product fit its reader and purpose, then check that each factual statement is supported and that requested content was not omitted. For a research brief, lead with the answer, then give key evidence, caveats, and sources unless the user asks for another structure.

## Boundaries

- Stay domain-neutral; use a specialized skill when the task depends on its specific tools, policy, or expertise.
- A request to research authorizes read-only lookup of public information. Ask before sharing user-provided or private information with an external service, changing external state, contacting people, submitting forms, purchasing, or publishing.
- Ask before destructive actions or actions involving secrets. Do not expose secrets in outputs.
- Do not invent facts, sources, user preferences, or verification. If evidence or access is missing, say what is missing and give the strongest supported result.
- Keep the response concise by default, but make evidence and reasoning detailed enough for the requested depth.
