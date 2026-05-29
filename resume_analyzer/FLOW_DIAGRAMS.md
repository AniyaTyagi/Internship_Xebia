# 📊 System Flow Diagrams - AI Resume Analyzer

## 1. User Flow Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    USER OPENS APPLICATION                    │
│                   http://localhost:5000                      │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    LANDING PAGE LOADS                        │
│  • Upload area displayed                                     │
│  • Job description textarea shown                            │
│  • Instructions visible                                      │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              USER UPLOADS RESUME (PDF)                       │
│  • Drag & drop OR click to browse                           │
│  • File validation (PDF only, <16MB)                        │
│  • Filename displayed                                        │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│         USER PASTES JOB DESCRIPTION (Optional)               │
│  • Copy from job posting                                     │
│  • Paste into textarea                                       │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              USER CLICKS "ANALYZE RESUME"                    │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                  LOADING SPINNER SHOWS                       │
│  "Analyzing your resume..."                                  │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              BACKEND PROCESSES REQUEST                       │
│  (See Backend Flow Diagram)                                  │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                 RESULTS DISPLAYED                            │
│  ┌──────────────────────────────────────────────┐           │
│  │  1. ATS Score (animated circle)              │           │
│  │  2. Extracted Skills (by category)           │           │
│  │  3. Keyword Analysis (match %)               │           │
│  │  4. Missing Keywords                         │           │
│  │  5. AI Recommendations                       │           │
│  │  6. Contact Information                      │           │
│  └──────────────────────────────────────────────┘           │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              USER REVIEWS RESULTS                            │
│  • Reads recommendations                                     │
│  • Notes missing keywords                                    │
│  • Checks ATS score                                         │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              USER TAKES ACTION                               │
│  Option A: Export JSON report                                │
│  Option B: Print analysis                                    │
│  Option C: Analyze another resume                            │
│  Option D: Update resume and re-analyze                      │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Backend Processing Flow

```
┌─────────────────────────────────────────────────────────────┐
│           POST /upload (Form Data Received)                  │
│  • resume: PDF file                                          │
│  • job_description: text                                     │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                  FILE VALIDATION                             │
│  ✓ File exists?                                             │
│  ✓ Is PDF?                                                  │
│  ✓ Size < 16MB?                                             │
└────────────────────────┬────────────────────────────────────┘
                         │
                    ┌────┴────┐
                    │  Valid? │
                    └────┬────┘
                         │
            ┌────────────┴────────────┐
            │                         │
           YES                       NO
            │                         │
            ▼                         ▼
┌──────────────────────┐    ┌──────────────────────┐
│   SAVE FILE          │    │  RETURN ERROR        │
│ • Secure filename    │    │  400 Bad Request     │
│ • Timestamp prefix   │    └──────────────────────┘
│ • Save to uploads/   │
└──────────┬───────────┘
           │
           ▼
┌─────────────────────────────────────────────────────────────┐
│              EXTRACT TEXT FROM PDF                           │
│  Primary: pdfplumber.open()                                  │
│  Fallback: PyPDF2.PdfReader()                               │
│  Result: resume_text (string)                                │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│           EXTRACT CONTACT INFORMATION                        │
│  • Email: regex pattern matching                             │
│  • Phone: regex pattern matching                             │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              EXTRACT SKILLS (AI Analysis)                    │
│  For each category in skill_database:                        │
│    For each skill in category:                               │
│      If skill in resume_text.lower():                        │
│        Add to found_skills                                   │
│  Group by category                                           │
│  Remove duplicates                                           │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│           KEYWORD MATCHING (If job_desc provided)            │
│  1. Tokenize resume and job description                      │
│  2. Convert to lowercase                                     │
│  3. Remove stop words                                        │
│  4. Calculate intersection (matched)                         │
│  5. Calculate difference (missing)                           │
│  6. Compute match percentage                                 │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              CALCULATE ATS SCORE                             │
│  Component 1: Skills Match (40 points)                       │
│    score += (matched_skills / required_skills) × 40          │
│                                                              │
│  Component 2: Keyword Match (30 points)                      │
│    score += match_percentage × 0.3                           │
│                                                              │
│  Component 3: Completeness (30 points)                       │
│    if has_email: score += 5                                 │
│    if has_phone: score += 5                                 │
│    if has_experience: score += 10                           │
│    if has_education: score += 5                             │
│    if has_projects: score += 5                              │
│                                                              │
│  Assign Grade: A+, A, B, C, D, or F                         │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│           GENERATE AI RECOMMENDATIONS                        │
│  Rule-based system:                                          │
│  • If score < 70: Add "Improve ATS Score"                   │
│  • If missing_keywords: Add "Add Missing Keywords"          │
│  • If skills < 5: Add "Add More Skills"                     │
│  • Always: Add "Use Action Verbs"                           │
│  • Always: Add "Quantify Achievements"                      │
│  • Always: Add "Tailor for Each Job"                        │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              BUILD JSON RESPONSE                             │
│  {                                                           │
│    "success": true,                                          │
│    "contact": {...},                                         │
│    "skills": {...},                                          │
│    "ats_score": {...},                                       │
│    "keyword_match": {...},                                   │
│    "recommendations": [...]                                  │
│  }                                                           │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              RETURN RESPONSE TO FRONTEND                     │
│  Status: 200 OK                                              │
│  Content-Type: application/json                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 3. MVC Architecture Flow

```
┌─────────────────────────────────────────────────────────────┐
│                         VIEW LAYER                           │
│                    (app/templates/)                          │
│  ┌──────────────────────────────────────────────┐           │
│  │  index.html                                  │           │
│  │  • Upload form                               │           │
│  │  • Results display                           │           │
│  │  • JavaScript interactions                   │           │
│  └──────────────────────────────────────────────┘           │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ HTTP Request
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    CONTROLLER LAYER                          │
│                  (app/controllers/)                          │
│  ┌──────────────────────────────────────────────┐           │
│  │  resume_controller.py                        │           │
│  │  • Route: /                                  │           │
│  │  • Route: /upload                            │           │
│  │  • Route: /analyze                           │           │
│  │  • Route: /export/<format>                   │           │
│  │                                              │           │
│  │  Responsibilities:                           │           │
│  │  • Handle HTTP requests                      │           │
│  │  • Validate input                            │           │
│  │  • Call model methods                        │           │
│  │  • Format responses                          │           │
│  │  • Handle errors                             │           │
│  └──────────────────────────────────────────────┘           │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ Method Calls
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                      MODEL LAYER                             │
│                    (app/models/)                             │
│  ┌──────────────────────────────────────────────┐           │
│  │  resume.py                                   │           │
│  │  • extract_text()                            │           │
│  │  • extract_contact_info()                    │           │
│  │  • to_dict()                                 │           │
│  └──────────────────────────────────────────────┘           │
│                                                              │
│  ┌──────────────────────────────────────────────┐           │
│  │  analyzer.py                                 │           │
│  │  • extract_skills()                          │           │
│  │  • match_keywords()                          │           │
│  │  • calculate_ats_score()                     │           │
│  │  • generate_recommendations()                │           │
│  └──────────────────────────────────────────────┘           │
│                                                              │
│  Responsibilities:                                           │
│  • Business logic                                            │
│  • Data processing                                           │
│  • AI/ML algorithms                                          │
│  • Data validation                                           │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ Return Data
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    CONTROLLER LAYER                          │
│                  (Formats Response)                          │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ JSON Response
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                         VIEW LAYER                           │
│                  (JavaScript Updates UI)                     │
└─────────────────────────────────────────────────────────────┘
```

---

## 4. Data Flow Diagram

```
┌──────────┐
│   USER   │
└────┬─────┘
     │
     │ 1. Upload PDF + Job Description
     │
     ▼
┌─────────────────┐
│   FRONTEND      │
│   (Browser)     │
│  • index.html   │
│  • main.js      │
│  • style.css    │
└────┬────────────┘
     │
     │ 2. POST /upload (FormData)
     │
     ▼
┌─────────────────────────────────┐
│   FLASK CONTROLLER              │
│   resume_controller.py          │
│   • Validate file               │
│   • Save to uploads/            │
└────┬────────────────────────────┘
     │
     │ 3. Create Resume object
     │
     ▼
┌─────────────────────────────────┐
│   RESUME MODEL                  │
│   resume.py                     │
│   • Extract text from PDF       │
│   • Extract contact info        │
└────┬────────────────────────────┘
     │
     │ 4. Pass text to Analyzer
     │
     ▼
┌─────────────────────────────────┐
│   ANALYZER MODEL                │
│   analyzer.py                   │
│   • Extract skills              │
│   • Match keywords              │
│   • Calculate ATS score         │
│   • Generate recommendations    │
└────┬────────────────────────────┘
     │
     │ 5. Return analysis results
     │
     ▼
┌─────────────────────────────────┐
│   FLASK CONTROLLER              │
│   • Format JSON response        │
└────┬────────────────────────────┘
     │
     │ 6. JSON Response
     │
     ▼
┌─────────────────┐
│   FRONTEND      │
│   • Parse JSON  │
│   • Update UI   │
│   • Show results│
└────┬────────────┘
     │
     │ 7. Display to user
     │
     ▼
┌──────────┐
│   USER   │
│  Views   │
│  Results │
└──────────┘
```

---

## 5. Skill Extraction Algorithm Flow

```
START
  │
  ▼
┌─────────────────────────────────┐
│ Load Skill Database             │
│ • 8 categories                  │
│ • 100+ skills                   │
└────┬────────────────────────────┘
     │
     ▼
┌─────────────────────────────────┐
│ Convert resume text to lowercase│
└────┬────────────────────────────┘
     │
     ▼
┌─────────────────────────────────┐
│ Initialize empty results:       │
│ • found_skills = []             │
│ • skill_categories = {}         │
└────┬────────────────────────────┘
     │
     ▼
┌─────────────────────────────────┐
│ FOR each category in database:  │
└────┬────────────────────────────┘
     │
     ▼
┌─────────────────────────────────┐
│   FOR each skill in category:   │
└────┬────────────────────────────┘
     │
     ▼
┌─────────────────────────────────┐
│   IF skill in resume_text:      │
└────┬────────────────────────────┘
     │
     ├─YES─► Add to found_skills
     │       Add to category_skills
     │
     └─NO──► Continue to next skill
     │
     ▼
┌─────────────────────────────────┐
│ Remove duplicates from results  │
└────┬────────────────────────────┘
     │
     ▼
┌─────────────────────────────────┐
│ Return:                         │
│ • all_skills (unique list)      │
│ • by_category (grouped)         │
│ • count (total number)          │
└────┬────────────────────────────┘
     │
     ▼
  END
```

---

## 6. ATS Score Calculation Flow

```
START: calculate_ats_score(resume_text, job_desc, skills)
  │
  ▼
┌─────────────────────────────────────────────┐
│ Initialize: score = 0, max_score = 100     │
└────┬────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────────┐
│ COMPONENT 1: Skills Match (40 points)      │
│                                             │
│ 1. Extract skills from job description     │
│ 2. Compare with resume skills              │
│ 3. Calculate match ratio                   │
│ 4. skill_score = match_ratio × 40          │
│ 5. score += skill_score                    │
└────┬────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────────┐
│ COMPONENT 2: Keyword Match (30 points)     │
│                                             │
│ 1. Match keywords between texts            │
│ 2. Get match_percentage                    │
│ 3. keyword_score = match_percentage × 0.3  │
│ 4. score += keyword_score                  │
└────┬────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────────┐
│ COMPONENT 3: Completeness (30 points)      │
│                                             │
│ Check for:                                  │
│ • Email present? +5 points                 │
│ • Phone present? +5 points                 │
│ • Experience section? +10 points           │
│ • Education section? +5 points             │
│ • Projects mentioned? +5 points            │
│                                             │
│ score += completeness_score                │
└────┬────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────────┐
│ Assign Grade based on score:               │
│ • 90-100: A+ (Excellent)                   │
│ • 80-89:  A  (Very Good)                   │
│ • 70-79:  B  (Good)                        │
│ • 60-69:  C  (Average)                     │
│ • 50-59:  D  (Below Average)               │
│ • 0-49:   F  (Poor)                        │
└────┬────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────────┐
│ Return:                                     │
│ • score (rounded to 2 decimals)            │
│ • grade (string)                           │
│ • feedback (list of details)               │
└────┬────────────────────────────────────────┘
     │
     ▼
  END
```

---

## 7. Error Handling Flow

```
┌─────────────────────────────────┐
│   User Action / Request         │
└────┬────────────────────────────┘
     │
     ▼
┌─────────────────────────────────┐
│   TRY: Process Request          │
└────┬────────────────────────────┘
     │
     ├─SUCCESS─► Return Results
     │
     └─ERROR──► ┌─────────────────────────────────┐
                │   CATCH Exception               │
                └────┬────────────────────────────┘
                     │
                     ▼
                ┌─────────────────────────────────┐
                │   Log Error Details             │
                └────┬────────────────────────────┘
                     │
                     ▼
                ┌─────────────────────────────────┐
                │   Format Error Response         │
                │   {                             │
                │     "error": "message",         │
                │     "status": 400/500           │
                │   }                             │
                └────┬────────────────────────────┘
                     │
                     ▼
                ┌─────────────────────────────────┐
                │   Return to Frontend            │
                └────┬────────────────────────────┘
                     │
                     ▼
                ┌─────────────────────────────────┐
                │   Display Error to User         │
                │   • Alert message               │
                │   • Show upload section again   │
                └─────────────────────────────────┘
```

---

## 8. File Upload Security Flow

```
┌─────────────────────────────────┐
│   File Upload Request           │
└────┬────────────────────────────┘
     │
     ▼
┌─────────────────────────────────┐
│   Check: File exists?           │
└────┬────────────────────────────┘
     │
     ├─NO──► Return Error 400
     │
     └─YES─► ┌─────────────────────────────────┐
             │   Check: File selected?         │
             └────┬────────────────────────────┘
                  │
                  ├─NO──► Return Error 400
                  │
                  └─YES─► ┌─────────────────────────────────┐
                          │   Check: Is PDF?                │
                          └────┬────────────────────────────┘
                               │
                               ├─NO──► Return Error 400
                               │
                               └─YES─► ┌─────────────────────────────────┐
                                       │   Check: Size < 16MB?           │
                                       └────┬────────────────────────────┘
                                            │
                                            ├─NO──► Return Error 400
                                            │
                                            └─YES─► ┌─────────────────────────────────┐
                                                    │   Secure Filename               │
                                                    │   • Remove special chars        │
                                                    │   • Add timestamp               │
                                                    └────┬────────────────────────────┘
                                                         │
                                                         ▼
                                                    ┌─────────────────────────────────┐
                                                    │   Save to uploads/              │
                                                    └────┬────────────────────────────┘
                                                         │
                                                         ▼
                                                    ┌─────────────────────────────────┐
                                                    │   Process File                  │
                                                    └─────────────────────────────────┘
```

---

These diagrams provide a complete visual understanding of how the AI Resume 
Analyzer works from user interaction to backend processing and data flow.

**Use these diagrams to:**
- Understand the system architecture
- Explain the project in interviews
- Debug issues
- Plan enhancements
- Document the system
