import os
import json
import re

BASE_DIR = r"c:\Users\sumuk\Desktop\onicha\resources"

expected_groups = {
    "GATE": [
        "syllabus", "mathematics", "programming", "data-structures", "algorithms",
        "operating-systems", "dbms", "computer-networks", "computer-organization",
        "digital-logic", "theory-of-computation", "compiler-design", "general-aptitude",
        "PYQs", "mock-tests", "revision"
    ],
    "CODING": [
        "programming-languages", "DSA", "competitive-programming", "problem-solving",
        "core-CS", "system-design", "development", "databases", "git-github",
        "linux", "cloud", "docker", "kubernetes", "AI-ML-engineering", "CUDA", "advanced"
    ],
    "SOCIAL": [
        "LinkedIn", "GitHub", "Kaggle", "portfolio", "networking", "personal-brand",
        "technical-writing", "communities"
    ],
    "CERTIFICATION": [
        "NPTEL", "AWS", "Microsoft", "Google-Cloud", "NVIDIA", "Coursera", "edX",
        "freeCodeCamp", "cybersecurity", "AI-ML", "data-science", "cloud",
        "finance", "quant", "other"
    ],
    "PROJECTS": [
        "AI-ML", "generative-AI", "computer-vision", "NLP", "data-science",
        "software-engineering", "full-stack", "backend", "cloud", "cybersecurity",
        "blockchain", "IoT", "quant-finance", "CUDA-GPU", "distributed-systems",
        "research", "open-source", "project-ideas"
    ],
    "COMPANIES": [
        "Stripe", "Blackstone", "NVIDIA", "Microsoft", "AWS", "Jane-Street",
        "internships", "placements", "aptitude", "technical-interviews",
        "behavioral-interviews", "resume", "MS-Abroad", "universities",
        "SOP", "LOR", "applications"
    ],
    "ACADEMICS": [
        "VTU", "BMSIT", "semester-1", "semester-2", "semester-3", "semester-4",
        "semester-5", "semester-6", "semester-7", "semester-8", "notes",
        "question-banks", "previous-year-papers", "labs", "viva"
    ],
    "EVENTS": [
        "hackathons", "coding-contests", "AI-ML-competitions", "Kaggle",
        "quant-finance", "research-conferences", "workshops", "developer-events",
        "open-source-programs", "fellowships", "internships", "achievements"
    ]
}

root_files = [
    "README.md", "CONTRIBUTING.md", "LICENSE", "CHANGELOG.md",
    "DAILY-TASKS.md", "PROGRESS.md", os.path.join("resources", "resource-database.json")
]

errors = []

# 1. Check Root Files
for rf in root_files:
    full_p = os.path.join(BASE_DIR, rf)
    if not os.path.exists(full_p):
        errors.append(f"Missing root file: {rf}")
    else:
        print(f"Verified Root File: {rf}")

# 2. Check 8 Groups & Subdirectories
for group, subdirs in expected_groups.items():
    grp_dir = os.path.join(BASE_DIR, group)
    grp_readme = os.path.join(grp_dir, "README.md")
    if not os.path.exists(grp_readme):
        errors.append(f"Missing group README: {group}/README.md")
    else:
        print(f"Verified Group Hub: {group}/README.md")
    
    for sub in subdirs:
        sub_readme = os.path.join(grp_dir, sub, "README.md")
        if not os.path.exists(sub_readme):
            errors.append(f"Missing subfolder README: {group}/{sub}/README.md")

# 3. Check JSON Database
db_path = os.path.join(BASE_DIR, "resources", "resource-database.json")
try:
    with open(db_path, "r", encoding="utf-8") as f:
        db_data = json.load(f)
    print(f"Verified JSON Database: {len(db_data)} entries.")
    
    required_keys = [
        "name", "url", "group", "subcategory", "type", "difficulty",
        "cost", "priority", "official", "description", "skills",
        "career_relevance", "last_verified"
    ]
    for idx, item in enumerate(db_data):
        for k in required_keys:
            if k not in item:
                errors.append(f"Database item {idx} ({item.get('name', 'unknown')}) missing key: {k}")
except Exception as e:
    errors.append(f"JSON Database error: {e}")

if errors:
    print(f"\nVerification FAILED with {len(errors)} issues:")
    for err in errors:
        print(f"  - {err}")
else:
    print("\nALL REPOSITORY FILES, DIRECTORIES, AND DATABASE STRUCTURES VERIFIED 100% SUCCESSFULLY!")
