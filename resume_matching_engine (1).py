# -*- coding: utf-8 -*-
"""
Redrob AI Campus Hackathon - Resume Matching Engine
No external libraries used. Windows-safe output.
"""

import math
SKILL_ALIASES = {
    # Languages
    "python": "python", "pyhton": "python",
    "java": "java",
    "javascript": "javascript", "javascrpit": "javascript", "js": "javascript",
    "typescript": "typescript", "typescrpit": "typescript",
    "c++": "cpp", "cpp": "cpp",
    "r": "r",
    "kotlin": "kotlin",
    # ML / Data
    "machinelearning": "machine_learning", "machine learning": "machine_learning",
    "ml": "machine_learning", "sklearn": "machine_learning",
    "deeplearning": "deep_learning", "deep learning": "deep_learning", "deep-learning": "deep_learning",
    "tensorflow": "tensorflow", "pytorch": "pytorch", "keras": "keras",
    "nlp": "nlp", "bert": "bert", "xgboost": "xgboost",
    "feature engineering": "feature_engineering",
    "statistics": "statistics", "stats": "statistics",
    "regression": "regression", "clustering": "clustering",
    "data-viz": "data_visualization", "data visualization": "data_visualization",
    "data viz": "data_visualization", "matplotlib": "data_visualization",
    "tableau": "data_visualization", "power-bi": "data_visualization",
    "power bi": "data_visualization", "powerbi": "data_visualization",
    "pandas": "pandas", "numpy": "numpy",
    # Web - Frontend
    "react": "react", "reacts": "react", "reactjs": "react",
    "vue": "vue", "vue.js": "vue", "vuejs": "vue",
    "redux": "redux", "tailwind": "tailwind",
    "html/css": "html_css", "html css": "html_css", "html": "html_css", "css": "html_css",
    "jest": "jest", "graphql": "graphql",
    # Web - Backend
    "node.js": "nodejs", "nodejs": "nodejs", "node js": "nodejs",
    "flask": "flask",
    "spring boot": "spring_boot", "springboot": "spring_boot",
    "rest api": "rest_api", "rest": "rest_api", "restapi": "rest_api",
    "microservices": "microservices",
    # Databases
    "sql": "sql", "mysql": "mysql", "mysq": "mysql",
    "postgresql": "postgresql", "postgres": "postgresql",
    "mongodb": "mongodb", "redis": "redis",
    # DevOps / Cloud
    "docker": "docker",
    "kubernetes": "kubernetes", "kubernates": "kubernetes", "k8s": "kubernetes",
    "ci/cd": "ci_cd", "cicd": "ci_cd", "ci cd": "ci_cd",
    "aws": "aws",
    # Mobile
    "android": "android", "firebase": "firebase",
    # CS Fundamentals
    "algorithms": "algorithms", "algoritms": "algorithms",
    "data structure": "data_structures", "data structures": "data_structures",
    "competitive programming": "competitive_programming",
    # Design
    "ui/ux": "ui_ux", "ui ux": "ui_ux", "figma": "figma",
}

# Sort alias keys longest-first so multi-word phrases are matched before single tokens
ALIAS_KEYS_SORTED = sorted(SKILL_ALIASES.keys(), key=lambda x: -len(x))


# ============================================================
# STEP 1 + 2: Normalize and Deduplicate skills
# ============================================================
def normalize_skills(raw_string):
    tokens = [t.strip().lower() for t in raw_string.split(",")]
    canonical_skills = []
    seen = set()

    for token in tokens:
        matched = False
        # Try multi-word keys first (longest first)
        for alias_key in ALIAS_KEYS_SORTED:
            if len(alias_key.split()) > 1 and alias_key == token:
                canonical = SKILL_ALIASES[alias_key]
                if canonical not in seen:
                    canonical_skills.append(canonical)
                    seen.add(canonical)
                matched = True
                break
        if not matched:
            if token in SKILL_ALIASES:
                canonical = SKILL_ALIASES[token]
                if canonical not in seen:
                    canonical_skills.append(canonical)
                    seen.add(canonical)
    return canonical_skills


# ============================================================
# RESUME DATA
# ============================================================
resumes = [
    {"id": "01", "name": "Arjun Sharma",    "raw": "Pyhton, MachineLearning, SQL, pandas, numpy, Deep-learning"},
    {"id": "02", "name": "Priya Nair",      "raw": "JavaScrpit, Reacts, Node.JS, MongoDb, REST api, HTML/CSS"},
    {"id": "03", "name": "Rahul Gupta",     "raw": "Java, Spring Boot, MySql, Microservices, Docker, kubernates"},
    {"id": "04", "name": "Sneha Patel",     "raw": "Python, TensorFlow, Keras, NLP, BERT, data-viz, matplotlib"},
    {"id": "05", "name": "Vikram Singh",    "raw": "C++, Algoritms, Data Structure, competitive programming, python"},
    {"id": "06", "name": "Ananya Krishnan", "raw": "javascript, vue.js, python, flask, PostgreSQL, AWS, CI/CD"},
    {"id": "07", "name": "Karan Mehta",     "raw": "Python, Sklearn, XGboost, feature engineering, SQL, tableau"},
    {"id": "08", "name": "Deepika Rao",     "raw": "Java, Android, Kotlin, Firebase, REST, UI/UX, figma"},
    {"id": "09", "name": "Aditya Kumar",    "raw": "Reactjs, TypeScrpit, GraphQL, redux, tailwind, nodejs, jest"},
    {"id": "10", "name": "Meera Iyer",      "raw": "python, R, statistics, ML, regression, clustering, Power-BI"},
]

# JD data - Required + Preferred skills combined
jds = [
    {"id": "JD-1", "label": "Kakao (ML Engineer)",
     "skills": "Python, Machine Learning, Deep Learning, TensorFlow, PyTorch, SQL, Data Visualization, NLP, BERT, Feature Engineering, Statistics"},
    {"id": "JD-2", "label": "Naver (Backend Engineer)",
     "skills": "Java, Spring Boot, MySQL, PostgreSQL, Microservices, Docker, Kubernetes, REST API, CI/CD, Redis"},
    {"id": "JD-3", "label": "Line (Frontend Engineer)",
     "skills": "JavaScript, React, Vue, TypeScript, REST API, HTML/CSS, Node.js, GraphQL, Redux, Jest, AWS"},
]


# ============================================================
# STEP 1+2: Normalize all resumes
# ============================================================
for r in resumes:
    r["skills"] = normalize_skills(r["raw"])

print("=" * 60)
print("  STEP 1+2 : NORMALIZED & DEDUPLICATED RESUME SKILLS")
print("=" * 60)
for r in resumes:
    print(f"  {r['name']:20s}  N={len(r['skills'])}  ->  {r['skills']}")


# ============================================================
# STEP 3: Build Vocabulary from resumes only, sorted A-Z
# ============================================================
vocab = sorted(set(skill for r in resumes for skill in r["skills"]))

print("\n" + "=" * 60)
print(f"  STEP 3 : VOCABULARY  ({len(vocab)} skills, sorted A-Z)")
print("=" * 60)
for i, v in enumerate(vocab):
    print(f"  [{i:02d}] {v}")


# ============================================================
# STEP 4: Compute df, IDF, and TF-IDF
# df(skill) = number of resumes containing the skill
# IDF       = ln(10 / df)
# TF        = 1 / N  (after dedup, each skill appears once)
# TF-IDF    = TF * IDF
# ============================================================
df = {skill: sum(1 for r in resumes if skill in r["skills"]) for skill in vocab}
idf = {skill: math.log(10 / df[skill]) for skill in vocab}

print("\n" + "=" * 60)
print("  STEP 4a : DOCUMENT FREQUENCY & IDF PER SKILL")
print("=" * 60)
print(f"  {'Skill':<30}  {'df':>4}  {'IDF':>10}")
print(f"  {'-'*30}  {'-'*4}  {'-'*10}")
for skill in vocab:
    print(f"  {skill:<30}  {df[skill]:>4}  {idf[skill]:>10.6f}")


def build_tfidf_vector(skills_list):
    N = len(skills_list)
    tf = 1 / N
    return [tf * idf[skill] if skill in skills_list else 0.0 for skill in vocab]


for r in resumes:
    r["tfidf"] = build_tfidf_vector(r["skills"])

print("\n" + "=" * 60)
print("  STEP 4b : TF-IDF VECTORS (non-zero entries only)")
print("=" * 60)
for r in resumes:
    N = len(r["skills"])
    tf = 1 / N
    print(f"\n  {r['name']}  (N={N},  TF = 1/{N} = {tf:.6f})")
    print(f"  {'Skill':<30}  {'TF':>10}  {'IDF':>10}  {'TF-IDF':>10}")
    print(f"  {'-'*30}  {'-'*10}  {'-'*10}  {'-'*10}")
    for i, skill in enumerate(vocab):
        val = r["tfidf"][i]
        if val > 0:
            print(f"  {skill:<30}  {tf:>10.6f}  {idf[skill]:>10.6f}  {val:>10.6f}")


# ============================================================
# STEP 5: JD Binary Vectors
# ============================================================
def build_jd_vector(raw):
    normalized = normalize_skills(raw)
    vector = [1 if skill in normalized else 0 for skill in vocab]
    return vector, normalized


for jd in jds:
    jd["vector"], jd["normalized"] = build_jd_vector(jd["skills"])

print("\n" + "=" * 60)
print("  STEP 5 : JD NORMALIZED SKILLS & BINARY VECTORS")
print("=" * 60)
for jd in jds:
    ones = [vocab[i] for i, v in enumerate(jd["vector"]) if v == 1]
    not_in_vocab = [s for s in jd["normalized"] if s not in vocab]
    print(f"\n  {jd['id']} - {jd['label']}")
    print(f"  Normalized     : {jd['normalized']}")
    print(f"  In vocab (1s)  : {ones}")
    if not_in_vocab:
        print(f"  NOT in vocab   : {not_in_vocab}  <-- skipped (not in any resume)")


# ============================================================
# STEP 6: Cosine Similarity
# ============================================================
def cosine_sim(a, b):
    dot   = sum(x * y for x, y in zip(a, b))
    mag_a = math.sqrt(sum(x * x for x in a))
    mag_b = math.sqrt(sum(x * x for x in b))
    if mag_a == 0 or mag_b == 0:
        return 0.0
    return dot / (mag_a * mag_b)


print("\n" + "=" * 60)
print("  STEP 6 : COSINE SIMILARITY RANKINGS")
print("=" * 60)

for jd in jds:
    scores = [(r["name"], cosine_sim(r["tfidf"], jd["vector"])) for r in resumes]
    scores.sort(key=lambda x: (-x[1], x[0]))   # desc score, alpha tie-break
    jd["rankings"] = scores

    print(f"\n  {jd['id']} - {jd['label']}")
    print(f"  {'Rank':<6} {'Candidate':<22} {'Score':>8}  Note")
    print(f"  {'-'*6} {'-'*22} {'-'*8}  {'-'*9}")
    for rank, (name, score) in enumerate(scores, 1):
        note = "<-- TOP 3" if rank <= 3 else ""
        print(f"  #{rank:<5} {name:<22} {score:>8.4f}  {note}")


# ============================================================
# FINAL ANSWER
# ============================================================
print("\n")
print("=" * 60)
print("  FINAL ANSWER")
print("=" * 60)
for jd in jds:
    print(f"\n  {jd['id']} - {jd['label']}")
    result = ", ".join(f"{n}({s:.2f})" for n, s in jd["rankings"][:3])
    print(f"  {result}")

print()
