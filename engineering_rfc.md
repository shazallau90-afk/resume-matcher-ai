# Engineering RFC: Smart Resume-to-Job Matching Assistant

**Project:** Resume Matcher AI  
**Week:** 1  
**Task:** 2 of 3 – Core Milestone  
**Status:** Proposed  
**Scale:** 50,000 Candidates and 5,000 Active Jobs

## 1. Two-Stage Architecture Flow

The Smart Resume-to-Job Matching Assistant uses a two-stage architecture to retrieve relevant jobs quickly and generate explainable match scores.

### Stage 1: Fast Recall

Stage 1 retrieves the top 100 potentially relevant jobs from 5,000 active job listings.

- A skill-based inverted index maps normalized skills to job IDs.
- Vector search identifies semantically similar skills and job descriptions.
- Candidate resume skills are extracted and normalized using a canonical skill taxonomy.
- Results from keyword and vector search are combined to retrieve the most relevant jobs.

**Performance Target:** Less than 25 milliseconds.

### Stage 2: Explainable Re-ranking

Stage 2 evaluates the top 100 retrieved jobs and calculates a match score between 0 and 100.

The scoring system uses the following weighted criteria:

| Matching Criteria | Weight |
|---|---:|
| Required Skills | 60% |
| Nice-to-have Skills | 20% |
| Relevant Experience | 15% |
| Education Relevance | 5% |
| **Total** | **100%** |

The re-ranking system also identifies matched skills, missing mandatory skills, and optional skills that candidates can develop.

Every score is accompanied by a breakdown so candidates and employers can understand why a particular match was generated.

**Performance Target:** Less than 125 milliseconds.

### Complete Architecture Flow

Resume Upload → Skill Extraction → Skill Normalization → Stage 1 Fast Recall → Top 100 Jobs → Stage 2 Explainable Re-ranking → Match Score → Missing Skills → Upskilling Recommendations.

## 2. Canonical Skill Taxonomy Design

A canonical skill taxonomy standardizes different names, abbreviations, and spellings of the same technical skill. This prevents the system from treating equivalent skills as different technologies.

### Skill Alias Mappings

| Skill Alias | Canonical Skill |
|---|---|
| Vue3 | vue |
| Vue.js | vue |
| scikit-learn | scikit-learn |
| sklearn | scikit-learn |
| Postgres | postgresql |
| PostgreSQL | postgresql |
| JS | javascript |
| Java Script | javascript |
| Py | python |
| Python 3 | python |
| Node.js | nodejs |
| Node JS | nodejs |
| K8s | kubernetes |
| React.js | react |
| ReactJS | react |

### Mandatory vs. Nice-to-have Skills

The taxonomy separates job skills into two categories:

**Mandatory Skills (Required):**

These are essential skills explicitly identified by employers as necessary for a job. Missing mandatory skills are reported separately and have a higher impact on the final match score.

**Nice-to-have Skills (Optional):**

These skills are beneficial but not compulsory. Candidates receive additional matching points when they possess these skills.

Each job stores its skills with a requirement type, either `required` or `optional`.

This separation ensures that candidates are not unfairly penalized for missing optional skills.

## 3. Explainable API JSON Contract

The Week 3 FastAPI endpoint will return a structured JSON response containing the match score, matched skills, missing skills, score breakdown, model version, and upskilling recommendations.

### Example API Response

```json
{
  "candidate_id": "C1024",
  "job_id": "J5001",
  "score": 82,
  "matched_required": [
    "python",
    "sql",
    "machine learning"
  ],
  "missing_required": [
    "docker"
  ],
  "matched_optional": [
    "pandas",
    "scikit-learn"
  ],
  "missing_optional": [
    "kubernetes"
  ],
  "score_breakdown": {
    "required_skills": 54,
    "optional_skills": 16,
    "experience": 8,
    "education": 4,
    "total": 82
  },
  "model_version": "resume-matcher-v1.0",
  "upskilling_tip": "Learn Docker fundamentals and practice containerizing a Python machine learning application."
}
```

### API Field Explanation

- `score`: Overall job compatibility score between 0 and 100.
- `matched_required`: Mandatory skills found in the candidate's resume.
- `missing_required`: Mandatory skills not found in the resume.
- `matched_optional`: Optional skills found in the resume.
- `missing_optional`: Optional skills not found in the resume.
- `score_breakdown`: Individual components contributing to the final score.
- `model_version`: Identifies the version of the matching model.
- `upskilling_tip`: Suggests practical skills the candidate can learn to improve their job compatibility.

The API contract provides transparency and allows the frontend to display understandable matching results.

## 4. Anti-Leakage Split, Fairness & Fallback Policy

### A. Chronological Data Splitting

Historical job application data will be divided chronologically instead of randomly.

The proposed dataset split is:

| Dataset | Time Period | Purpose |
|---|---|---|
| Training | January–April | Model development |
| Validation | May | Model tuning |
| Testing | June | Final evaluation |

**Why chronological splitting?**

Random splitting can introduce data leakage when applications from similar hiring periods or related recruitment processes appear in both training and testing datasets.

Chronological splitting ensures that the system learns from historical data and evaluates performance on later, unseen applications. This better represents real-world job matching conditions.

### B. Fairness and Proxy Feature Exclusion

The matching system will exclude sensitive or potentially discriminatory proxy features from its scoring process.

The following features will not contribute to candidate match scores:

- Gender
- Age
- City-based stereotypes
- University name or institutional prestige

Instead, the system will focus on job-relevant qualifications, skills, and professional experience.

Fairness testing will also monitor whether irrelevant demographic or background characteristics are associated with systematic differences in matching outcomes.

### C. Embedding Model Failure and Fallback Policy

If the embedding model fails to load or becomes unavailable, the system will automatically switch to keyword-based retrieval.

**Fallback Procedure:**

1. Detect embedding model initialization or inference failure.
2. Activate the skill-based inverted index.
3. Normalize candidate and job skills using the canonical taxonomy.
4. Retrieve relevant jobs using keyword and skill matching.
5. Continue with the explainable re-ranking stage.
6. Log the failure for monitoring and debugging.

This fallback strategy ensures that the application remains functional even when semantic search is unavailable.

## Conclusion

The proposed Smart Resume-to-Job Matching Assistant combines fast job retrieval, explainable scoring, standardized skill mapping, chronological evaluation, fairness considerations, and reliable fallback mechanisms.

The architecture is designed to support 50,000 candidates and 5,000 active jobs while providing transparent and understandable job recommendations.

The proposed latency figures are engineering targets that will be validated through performance testing during implementation.
