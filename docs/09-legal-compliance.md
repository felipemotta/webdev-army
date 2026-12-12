# Swiss and EU legal compliance

Legal requirements depend on where the business operates, who uses the site and how data is handled. The Swiss and EU specialists identify applicable obligations and help turn them into verifiable requirements; they do not provide legal certification.

## What the specialists assess

| Area | Swiss auditor | EU auditor |
| --- | --- | --- |
| Privacy | FADP / DSG | GDPR and territorial scope |
| Cookies and tracking | Applicable Swiss telecom rules and FDPIC guidance | ePrivacy and national implementation |
| Legal notice | Applicable Swiss disclosure duties | Applicable EU and national duties |
| E-commerce and pricing | Swiss unfair competition and pricing rules | EU consumer rules and national implementation |
| Terms of use / sale | Swiss contractual rules | Applicable EU and national contractual rules |
| Accessibility | Applicable Swiss requirements | European Accessibility Act scope and national implementation |
| International data transfers | Swiss transfer requirements | GDPR transfer requirements |
| Children's data | Applicable Swiss protections | GDPR and national protections |

Auditors establish jurisdiction, actual processing, business model and applicable obligations before drafting requirements. Consult current primary sources for the relevant market, distinguish law from best practice, and escalate material uncertainty to qualified counsel. AI auditing is issue-spotting and implementation support, not certification.

## Example: adding analytics

```mermaid
flowchart TD
    R["Request: add analytics"] --> D["Inventory vendor, data, purposes and markets"]
    D --> CH["Swiss auditor<br/>Assess applicability"]
    D --> EU["EU auditor<br/>Assess applicability"]
    CH --> P["Product + architecture<br/>Testable requirements and design"]
    EU --> P
    P --> S["Security + network<br/>Review vendor and data flows"]
    S --> B["Developer + tester<br/>Implement and verify actual behavior"]
    B --> V["Legal + release review<br/>Trace requirements to evidence"]
    V --> O["Owner decision / counsel if needed"]
```

If consent is legally required, verify no premature activation, meaningful rejection, withdrawal, and actual network/storage behavior. Do not add banners automatically when unnecessary or rely on generic legal text. See [legal compliance skill](../.agents/skills/legal-compliance/SKILL.md) and [primary-source register](../web-army/sources.md).

---

[Main README](../README.md) · [All chapters](README.md)

## Site navigation
See [site architecture and SEO](21-site-architecture-seo.md) for legal route applicability and grouped footer. Demo copy is not production-ready legal advice.
