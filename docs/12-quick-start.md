# Quick start

Use this guide to add WebDev Army to a new or existing website. The central kit stays separate from your website's code and business context.

[Main README](../README.md) · [Documentation](README.md)

## 1. Prepare your tools

Install Git, either Codex or Claude Code, and Python 3.11+ if you want to use the optional installer and validator. Authenticate your chosen AI tool. You do not need a GitHub account to view the local examples.

```bash
git clone https://github.com/felipemotta/webdev-army.git
cd webdev-army
python scripts/validate.py
```

To preview the examples, open `examples/flagship/index.html` locally in a browser. No build step is needed.

## 2. Install the kit in your website folder

From the kit root, choose a separate folder (replace the sample path):

```bash
python scripts/install.py ../my-website
```

This copies the shared instructions, native adapters, skills, policies, creative library, evaluation and reference material, and project templates. Identical files are skipped; existing project files are preserved. Conflicting kit files are reported for manual review. Review the result before committing. The installer is not an automatic updater or website generator.

Manual alternative: copy `AGENTS.md`, `CLAUDE.md`, `agents/`, `.codex/`, `.claude/`, `.agents/`, `web-army/`, `creative-library/`, `evaluation/`, `references/` and `project/` into the website root, including hidden folders, reviewing conflicts first.

## 3. Describe the website you want

Start with the brief and brand. The orchestrator can help fill in the remaining context as needed. Mark unknowns honestly; never add secrets or customer records.

| File | What to provide |
| --- | --- |
| [Business brief](../project/brief.md) | Audience, goal, offer and success criteria |
| [Brand](../project/brand.md) | Identity, positioning, visual references |
| [Data inventory](../project/data-inventory.md) | Markets, data, vendors and hosting |
| [Technical requirements](../project/technical-requirements.md) | Current stack, budget, traffic and constraints |
| [Experience requirements](../project/experience-requirements.md) | Layout, interactions and motion preferences |
| [Creative direction](../project/creative-direction.md), [references](../project/visual-references.md), [assets](../project/asset-manifest.md) | Artistic concept, inspirations and asset rights when relevant |

For new sites and major redesigns, the army also defines a [site map](../project/site-map.md), [SEO plan](../project/seo-plan.md) and [motion storyboard](../project/motion-spec.md).

## 4. Start the army

Open the **website root**, not the central kit, in Codex or Claude Code. Review project trust and tool permissions. Run `codex` or `claude` from that folder if you use the CLI. Check [native agent discovery](17-platform-independence.md) before relying on independent reviews.

Use the [full start prompt](../project/start-prompt.md), or begin with:

```text
Act as my WebDev Army orchestrator. Read AGENTS.md and the applicable
workflow, gates, project context and skills. Inspect the existing website.
Select only the specialists needed. Propose a creative direction and the
simplest maintainable approach. Apply clean-code, testing and relevant
security, privacy and legal checks. Report actual evidence and risks.
Do not publish, push or change production without my approval.
My objective is: [describe your website or change].
```

## 5. Review the result

Approve major creative and technology decisions. Ask for actual browser previews, test results, known limitations and remaining risks. Approve publication only when relevant gates are satisfied. See [delivery workflow](04-delivery-workflow.md) and [quality gates](10-definition-of-done.md).

## Which tool should I use?

| Tool | Best use |
| --- | --- |
| ChatGPT | Strategy, requirements, creative critique and planning; provide repo access where available |
| Codex | Native specialist adapters, implementation and tests |
| Claude Code | Native specialist adapters, implementation and tests |

Ordinary chat role passes are not independent native agents. Tool availability and permissions affect execution. See [engine comparison](18-engine-comparison.md) for a fair comparison.

## Updating an existing installation

Choose a reviewed kit release, then rerun the installer and resolve kit conflicts manually. Preserve website-specific context. Do not reinitialize an existing Git repository, recreate an existing tag or silently overwrite local changes. For kit maintenance, see [contributing](../CONTRIBUTING.md).
