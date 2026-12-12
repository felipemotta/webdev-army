# Quick start

### 1. Create the central repository

Create a public or private GitHub repository (review for secrets before publishing) (suggested name: `webdev-army`). Place the kit files at its root, including hidden directories. Review the files before committing.

```bash
git init
git add .
git commit -m "Initialize WebDev Army"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/webdev-army.git
git push -u origin main
git tag v2.0.0
git push origin v2.0.0
```

If the repository already exists, do not reinitialize it or recreate an existing tag; commit the reviewed upgrade on a branch instead.

### 2. Install the kit into a website repository

Clone or create the website separately from the central kit. Copy `AGENTS.md`, `CLAUDE.md`, `agents/`, `.codex/`, `.claude/`, `.agents/`, `web-army/`, `creative-library/`, `evaluation/`, `references/` and `project/` into its root, reviewing conflicts and preserving existing project context. Alternatively, use the optional kit installer and validator (Python 3.11+ required for these utilities only):

```bash
python /path/to/webdev-army/scripts/validate.py
python /path/to/webdev-army/scripts/install.py /path/to/my-website
```

The installer copies `AGENTS.md`, `CLAUDE.md`, `agents/`, `.codex/`, `.claude/`, `.agents/`, `web-army/`, `creative-library/`, `evaluation/`, `references/` and `project/`. It preserves existing project files, skips identical files and reports conflicting kit files for manual review rather than overwriting them. Commit the reviewed result in the website repository.

### 3. Provide the business context

Complete the following files in the website repository. Mark unknowns honestly; never include credentials or customer records.

| File | Input |
| --- | --- |
| [project/brief.md](../project/brief.md) | Business goals, audience, offering, scope, success measures |
| [project/brand.md](../project/brand.md) | Positioning, identity, visual references, approved constraints |
| [project/data-inventory.md](../project/data-inventory.md) | Markets, hosting, vendors, data flows, processing and retention |
| [project/technical-requirements.md](../project/technical-requirements.md) | Existing stack, hosting, traffic, budget and technical constraints |
| [project/experience-requirements.md](../project/experience-requirements.md) | Visual references, interactions, animation complexity and fallbacks |

The orchestrator co-authors [site map](../project/site-map.md), [SEO plan](../project/seo-plan.md) and [motion storyboard](../project/motion-spec.md) for new sites or significant redesigns.

### 4. Start the orchestrator

Open the **website root**, not the central kit, in Codex or Claude Code (CLI or IDE). Review and trust project settings only if appropriate. Use [the full start prompt](../project/start-prompt.md) or the following short version:

```text
Act as my WebDev Army orchestrator.
Read AGENTS.md, agents/orchestrator.md and the applicable workflow, gates, project context and skills.
Inspect the existing repository. Select the smallest appropriate set of specialists.
Challenge weak business and branding assumptions and propose the simplest solution.
Use technology-intelligence for material stack, UI or animation decisions; compare alternatives and record evidence.
Apply ub-mode, embedded testing and independent review for relevant code changes.
Reassess legal, privacy and security requirements where applicable.
Report actual evidence, risks, decisions and release readiness.
Do not publish, push or make production changes without my explicit approval.
My objective is: [describe your website or change].
```

### 5. Use with ChatGPT, Codex and Claude Code

| Environment | Best use |
| --- | --- |
| ChatGPT | Business strategy, branding, requirements, design critique and specialist-informed recommendations. Give access to the kit and website repositories through GitHub where supported. |
| Codex | Native TOML adapters and shared skills; implementation and testing. |
| Claude Code | Native Markdown adapters and skill wrappers; implementation and testing. |

Run `codex` or `claude` from the website root after installing the respective tool and authenticating. See [native discovery smoke test](17-platform-independence.md) before relying on independent reviews. See [comparison workflow](18-engine-comparison.md) to compare outcomes.

For each business, keep a separate ChatGPT Project if useful, with the central kit URL and website URL in its instructions. Ask naturally: “Redesign the homepage for conversion,” “Fix the mobile navigation,” “Add a newsletter,” or “Review readiness for launch.” The orchestrator routes relevant expertise. Ordinary chat role passes must not be represented as independently executed agents or verified code tests.

---

[Main README](../README.md) · [All chapters](README.md)

The 2.0 installer also copies creative-library, evaluation and references; complete the new creative-direction, visual-references and asset-manifest templates when applicable.
