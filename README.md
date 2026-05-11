# Resume Matching Engine
### Redrob AI Campus Hackathon — Individual Competition

---

## Problem Statement

Given **10 resumes** from Indian university students and **3 Job Descriptions** from Korean technology companies, build a program that:

- Normalizes noisy resume skill data
- Computes TF-IDF vectors for resumes
- Builds binary vectors for job descriptions
- Calculates cosine similarity between resumes and JDs
- Outputs the Top 3 matching candidates per JD

---

## How It Works — Step by Step

### Step 1 — Skill Normalization
Raw resume skills contain typos (`Pyhton`), mixed cases (`MachineLearning`), and multi-word phrases (`feature engineering`). Each token is:
- Split on commas
- Lowercased
- Matched against `SKILL_ALIASES` (multi-word phrases matched first)
- Discarded if not found in the alias map

### Step 2 — Deduplication
After normalization, each canonical skill appears only once per resume. For example, both `data-viz` and `matplotlib` map to `data_visualization` — only one entry is kept.

### Step 3 — Vocabulary Construction
A shared vocabulary is built from all normalized, deduplicated resume skills — sorted alphabetically. This same order is used for all vectors.

### Step 4 — TF-IDF Computation
Treats the 10 resumes as the complete corpus. Computed using exact formulas:

```
TF(skill, resume)  =  1 / N
                       where N = total unique skills in the resume

IDF(skill)         =  ln( 10 / df(skill) )
                       where df = number of resumes containing the skill

TF-IDF             =  TF × IDF
```

> No external libraries used. Natural log, no smoothing.

### Step 5 — JD Binary Vectors
Each JD's required + preferred skills are normalized using the same alias map and converted to a binary vector (1 = skill present, 0 = absent) over the same vocabulary.

### Step 6 — Cosine Similarity & Ranking
```
Cosine(A, B) = (A · B) / (|A| × |B|)

where:
  A  = Resume TF-IDF vector
  B  = JD binary vector
  |A| = Euclidean norm of A
```
Candidates are ranked descending by score. Ties broken alphabetically.

---

## Results

```
JD-1 — Kakao (ML Engineer)
Sneha Patel(0.57), Karan Mehta(0.53), Arjun Sharma(0.40)

JD-2 — Naver (Backend Engineer)
Rahul Gupta(0.81), Ananya Krishnan(0.28), Deepika Rao(0.19)

JD-3 — Line (Frontend Engineer)
Aditya Kumar(0.67), Priya Nair(0.58), Ananya Krishnan(0.35)
```

---

## Project Structure

```
resume-matching-engine/
│
├── resume_matching_engine.py   # Main solution — all logic in one file
└── README.md                   # This file
```

---

## Running the Code

**Requirements:** Python 3.x only. No pip installs needed.

```bash
python resume_matching_engine.py
```

**Output includes:**
- Normalized skills per resume
- Full vocabulary (48 skills)
- Document frequency and IDF per skill
- TF-IDF vectors (non-zero entries)
- JD binary vectors
- Cosine similarity rankings for all 10 candidates per JD
- Final Top 3 answer

---

## Libraries Used

| Library | Purpose |
|---------|---------|
| `math`  | `math.log()` for IDF, `math.sqrt()` for Euclidean norm |

No external libraries (numpy, pandas, scikit-learn etc.) were used — as per competition rules.

---

## Key Design Decisions

**Multi-word phrase matching first** — The alias map contains entries like `"feature engineering"`, `"spring boot"`, `"data structure"`. These are matched before single-token lookup to prevent partial mismatches.

**Vocabulary from resumes only** — Skills like `pytorch` and `redis` appear in JDs but in no resume, so they never enter the vocabulary and are correctly excluded from binary vectors.

**IDF penalizes common skills** — `python` appears in 6 of 10 resumes → IDF = ln(10/6) = 0.51 (low weight). Rare skills like `kubernetes`, `bert`, `graphql` appear in only 1 resume → IDF = ln(10/1) = 2.30 (high weight). This rewards specialization.

**Cosine similarity normalizes for resume length** — A candidate with 5 skills isn't unfairly penalized vs one with 10.

---

## Sample Intermediate Output

```
STEP 4a : DOCUMENT FREQUENCY & IDF PER SKILL
Skill                             df         IDF
------------------------------  ----  ----------
data_visualization                 3    1.203973
machine_learning                   3    1.203973
python                             6    0.510826
bert                               1    2.302585
kubernetes                         1    2.302585
```

---

## Competition Details

| Field | Detail |
|-------|--------|
| Event | Redrob AI Campus Hackathon |
| Powered by | McKinley Rice |
| Duration | 60 Minutes |
| Type | Individual |
| AI Tool | Redrob AI |
| Language | Python |
