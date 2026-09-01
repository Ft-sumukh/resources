# Changelog

All notable changes to the `career-roadmap-resource-hub` repository will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.0.0] - 2026-09-01

### Added
- **Repository Architecture**: Established the complete 8-group taxonomy comprising 5 Base groups (`GATE`, `CODING`, `SOCIAL`, `CERTIFICATION`, `PROJECTS`) and 3 Support/Outcome groups (`COMPANIES`, `ACADEMICS`, `EVENTS`).
- **Unified Resource Database (`resources/resource-database.json`)**: Built a structured, machine-readable catalog of 100+ vetted resources with full schema compliance (`name`, `url`, `group`, `subcategory`, `type`, `difficulty`, `cost`, `priority`, `official`, `description`, `skills`, `career_relevance`, `last_verified`).
- **Curated GitHub Repositories Index**: Dedicated GitHub resource sections integrated across all 8 groups with cross-group mapping, evaluation tags (Stars, Activity, Maintenance status, Educational value), and priority rankings.
- **GATE CSE Master Library (`GATE/`)**:
  - 15 subject subdirectories covering Mathematics, Programming, Data Structures, Algorithms, OS, DBMS, CN, COA, Digital Logic, TOC, Compiler Design, and Aptitude.
  - Previous Year Questions (PYQs 1987–2026) integration with GateOverflow, NPTEL IIT/IISc lectures, and standard reference textbooks.
  - Revision formula sheets, short notes, and mock test analytics strategies.
- **Coding & Systems Engineering Hub (`CODING/`)**:
  - Structured modules for Programming Languages (C, C++, Python, Java, JS), DSA, Competitive Programming, Problem Solving (LeetCode, Striver A2Z, NeetCode 150).
  - Core CS (OS, DBMS, CN), System Design (HLD & LLD), Linux, Git, Docker, Kubernetes, Cloud, CUDA GPU programming, and Distributed Systems.
- **Professional Presence & Branding (`SOCIAL/`)**:
  - Comprehensive playbooks for LinkedIn profile optimization, recruiter outreach templates, GitHub profile READMEs, Kaggle rank progression, portfolio hosting on Vercel/GitHub Pages, and technical writing.
- **Certification Evaluation Matrix (`CERTIFICATION/`)**:
  - Rigorous ROI & industry recognition evaluation for NPTEL, AWS, Microsoft Azure, Google Cloud, NVIDIA DLI, Coursera/DeepLearning.AI, edX, freeCodeCamp, Cybersecurity, and Quantitative Finance credentials.
- **Tiered Project Library (`PROJECTS/`)**:
  - Classifications from Beginner to Flagship/Research across AI/ML, Generative AI, Computer Vision, NLP, Full-Stack, Backend, Distributed Systems, Cloud, Quant Finance, and CUDA GPU kernels.
  - Tailored project blueprints explicitly mapped to hiring expectations for NVIDIA, Microsoft, AWS, Stripe, Blackstone, Jane Street, and MS admissions.
- **Company Intelligence & Placement Master Guide (`COMPANIES/`)**:
  - Deep-dive hiring blueprints for Stripe, Blackstone, NVIDIA, Microsoft, AWS, and Jane Street covering interview patterns, DSA bars, core CS expectations, and behavioral principles.
  - Resume ATS guides, Overleaf LaTeX templates (Jake's Resume / Deedy), Placement OA strategy, Aptitude syllabus, and complete MS Abroad roadmap (GRE, TOEFL, IELTS, SOP, LOR, University selection).
- **Academic Synergy & College Hub (`ACADEMICS/`)**:
  - Detailed VTU & BMSIT CSE curriculum mapping across Semesters 1 through 8.
  - Cross-discipline matrix aligning Academic subjects $\to$ GATE CSE $\to$ Coding Interviews.
  - Lecture notes, lab manuals, viva-voce question banks, and VTU previous year question papers.
- **Opportunity & Event Discovery Matrix (`EVENTS/`)**:
  - Real-time directory and strategy guides for Hackathons (SIH, Devfolio, MLH), Coding Contests (ICPC, Codeforces, LeetCode, Meta Hacker Cup), AI/ML & Kaggle competitions, Quant competitions (Jane Street ETC, Citadel Datathon), Open Source programs (GSoC, Outreachy, LFX, MLH Fellowship), and Research Conferences (NeurIPS, CVPR, SIGCOMM).
- **Daily Execution Protocol (`DAILY-TASKS.md`)**:
  - A balanced, non-burnout 60-minute daily routine (GATE: 15m, CODING: 20m, PROJECT: 10m, SOCIAL: 5m, CERTIFICATION: 10m) plus a 15–30m Bedtime Bonus.
- **Progress & Milestone Tracker (`PROGRESS.md`)**:
  - Checklist-driven streak tracker, weekly sprint log, and milestone audits.
- **Maintenance & Contribution Protocols**:
  - Established `CONTRIBUTING.md` defining strict quality control, link verification procedures, periodic maintenance audits, and evaluation criteria.

---

### Maintenance & Audit Guidelines
Whenever performing a periodic update:
1. Validate all external URLs to eliminate dead links or redirects.
2. Verify pricing, platform availability, and updated course iterations.
3. Update `last_verified` dates across READMEs and `resources/resource-database.json`.
4. Log all additions, updates, and deprecations in this changelog.
