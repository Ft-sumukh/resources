# Contributing & Maintenance Guidelines

Welcome to the **Career Roadmap Resource Hub**! This repository is designed to be a pristine, authoritative, and battle-tested reference library for Computer Science & Engineering students and professionals.

To prevent link-rot, spam, and low-quality tutorials, every contribution and periodic maintenance pass must strictly adhere to the following standards.

---

## 📌 Core Principles

1. **Quality over Quantity**: We do not collect link dumps. A single canonical, world-class resource is prioritized over ten generic tutorial blogs.
2. **Official First**: Always prefer official documentation, original papers, accredited university materials, and primary source platforms over third-party re-hashes.
3. **No Fabrication**: Never guess URLs, pricing, or course availability. If a piece of data is unverified, tag it as `"Needs verification"` or omit it.
4. **Cross-Discipline Utility**: Resources that simultaneously advance GATE, technical interviews, and system engineering should be cross-linked.

---

## 🔍 Resource Evaluation Rubric

Every resource added to this repository must be categorized under one of the 8 canonical groups:
- **Base Groups**: `GATE`, `CODING`, `SOCIAL`, `CERTIFICATION`, `PROJECTS`
- **Support/Outcome Groups**: `COMPANIES`, `ACADEMICS`, `EVENTS`

### 1. Priority Tiers

| Priority Tier | Criteria & Usage |
| :--- | :--- |
| **🔥 S-TIER** | Gold-standard, indispensable, career-defining resource (e.g., CLRS, CS50, GateOverflow, OSTEP, NeetCode 150). Must be completed or deeply studied. |
| **⭐ A-TIER** | Outstanding, highly structured, comprehensive reference with high production value and direct career relevance. |
| **📚 B-TIER** | Solid supplementary resource for specific deep-dives, alternate explanations, or niche topics. |
| **💡 OPTIONAL**| Niche, advanced, or auxiliary materials for specialized exploration. |
| **❌ AVOID** | Low-quality, paywalled spam, outdated syllabus, clickbait, or shallow content. |

### 2. Allowed Resource Types

- `Course`
- `Certification`
- `Documentation`
- `Practice`
- `Book`
- `YouTube`
- `Platform`
- `Community`
- `Dataset`
- `Tool`
- `Competition`
- `Hackathon`
- `Research`
- `Career`
- `Interview`
- `University`
- `Job Board`

---

## 🐙 GitHub Repository Evaluation Framework

GitHub repositories added to the hub must be thoroughly evaluated across multiple dimensions:

```
                      ┌─────────────────────────────────────────┐
                      │     GitHub Repository Health Check      │
                      └────────────────────┬────────────────────┘
                                           │
         ┌──────────────────┬──────────────┴──────────────┬──────────────────┐
         ▼                  ▼                             ▼                  ▼
   ⭐ Star Count      📅 Commit Activity           📖 Documentation    💻 Code & Arch Quality
   & Community Trust   (Active vs Archived)         (Clarity & Guides)  (Production-Grade vs Toy)
```

### Evaluation Criteria:
- **⭐ Community Proof**: Verified stars, forks, and community adoption.
- **📅 Maintenance Velocity**: Look for recent commits, active issue responses, and PR handling. Repositories with no activity for >2 years must be labeled `⚠️ OUTDATED` or `📚 REFERENCE`.
- **📖 Documentation Standard**: Clear README, setup instructions, diagrams, and educational context.
- **💻 Technical Rigor**: High-quality code style, testing suites, modular architecture, and real-world applicability.
- **🎯 Career Relevance**: Direct synergy with target companies (e.g., Stripe, NVIDIA, Microsoft, AWS, Blackstone, Jane Street) or MS CS programs.

### Status Classifications:
- `🔥 HIGHLY RECOMMENDED`: Industry-standard, exceptionally maintained, essential learning or starter repo.
- `⭐ RECOMMENDED`: High-quality, actively updated repository with strong educational value.
- `📚 REFERENCE`: Valuable code examples, research benchmarks, or conceptual architectures (may have lower commit frequency).
- `⚠️ OUTDATED`: Useful historical reference, but uses deprecated libraries or legacy syntax.
- `❌ AVOID`: Incomplete toy dumps, broken clones, or spam.

### GitHub Entry Template:

```markdown
### [Repository Name](https://github.com/owner/repo)
- **Author/Org**: `owner`
- **Stars**: `~XX,XXX+` | **Language**: `C++ / Python / Go`
- **Priority**: 🔥 HIGHLY RECOMMENDED
- **Status**: Active (Maintained)
- **Related Groups**: `CODING` → `GATE` → `COMPANIES`
- **Description**: Concise summary of what the repository contains.
- **What You'll Learn**: Core skills, design patterns, or algorithms taught.
- **Why It Is Useful**: Why this repo beats alternatives.
- **Last Verified**: `2026-09-01`
```

---

## 🗄️ Master Database Schema (`resources/resource-database.json`)

When adding a new resource, ensure a corresponding entry is added to `resources/resource-database.json` matching this JSON schema:

```json
{
  "name": "Resource Name",
  "url": "https://example.com",
  "group": "CODING",
  "subcategory": "system-design",
  "type": "Documentation",
  "difficulty": "Intermediate",
  "cost": "Free",
  "priority": "S-TIER",
  "official": true,
  "description": "Comprehensive guide covering distributed system design patterns, scalability, and high-level architecture.",
  "skills": ["Distributed Systems", "Caching", "Load Balancing", "Sharding", "Microservices"],
  "career_relevance": ["Stripe", "AWS", "Microsoft", "System Design Rounds"],
  "last_verified": "2026-09-01"
}
```

### Schema Rules:
- `group`: Must match one of `GATE`, `CODING`, `SOCIAL`, `CERTIFICATION`, `PROJECTS`, `COMPANIES`, `ACADEMICS`, `EVENTS`.
- `cost`: Must specify `"Free"`, `"Paid"`, or `"Freemium"`.
- `difficulty`: `"Beginner"`, `"Intermediate"`, `"Advanced"`, or `"All Levels"`.
- `priority`: `"S-TIER"`, `"A-TIER"`, `"B-TIER"`, `"OPTIONAL"`, or `"AVOID"`.
- `official`: Boolean (`true` / `false`).
- `last_verified`: Format `YYYY-MM-DD`.

---

## 🔄 Periodic Maintenance & Audit Protocol

Whenever an audit or update is triggered:

1. **Dead Link Inspection**: Verify HTTP status codes for external links. Replace broken URLs with canonical modern equivalents or official mirrors.
2. **Curricular & Exam Verification**: Review GATE CSE syllabus notifications, VTU schemes (2021/2022/current), and certification provider changes (AWS exam version codes, Microsoft exam updates, NPTEL course offerings).
3. **Price & Eligibility Audits**: Check certification exam voucher fees, student discount availability (e.g., GitHub Student Developer Pack, AWS Educate, Azure for Students), and registration deadlines.
4. **Re-Ranking Review**: Elevate resources that have proven their value; deprecate or mark outdated ones.
5. **Changelog Record**: Summarize all additions, modifications, and removals in `CHANGELOG.md`.

---

## 🚀 Pull Request Checklist

Before submitting a PR:
- [ ] Resource matches one of the 8 canonical categories.
- [ ] URL is active, secure (`https://`), and links to the primary authoritative source.
- [ ] Price (Free/Paid) is explicitly stated.
- [ ] Formatted using standard Markdown tables or cards.
- [ ] Added to `resources/resource-database.json` with all required fields.
- [ ] Internal relative markdown links verified.
- [ ] Updated `last_verified` date set to `YYYY-MM-DD`.
