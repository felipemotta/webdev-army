# Writing and maintaining documentation

Good documentation helps someone decide what to do next. Start with the reader's goal, not the implementation detail.

## Writing standard

- Explain what a concept is, why it matters and how to use it before technical details.
- Prefer short paragraphs, descriptive headings and one idea per section.
- Define unfamiliar terms at first use. Keep exact commands, constraints, evidence and references where they matter.
- Use tables for comparisons and diagrams for relationships, not decoration.
- Distinguish examples, recommendations, requirements and verified results. Never imply that an unrun test passed.
- Link to the authoritative technical policy instead of repeating it in several documents.

## Make a change

Edit ordinary Markdown directly. No build, generator or GitHub Action is required. GitHub opens linked chapters separately; it does not transclude them automatically.

When adding a page, link it from the [documentation index](README.md) and, when useful, the [main README](../README.md). Use relative links, native Mermaid diagrams, and descriptive image alt text. Keep historical verification records accurate.

Before submitting, read the page as a newcomer, check links and run `python scripts/validate.py` from the repository root. See the [contribution guide](../CONTRIBUTING.md).
