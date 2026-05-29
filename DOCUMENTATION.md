# Project Documentation - AI Resume Analyzer

## Table of Contents
1. [Architecture Overview](#architecture-overview)
2. [MVC Structure](#mvc-structure)
3. [API Documentation](#api-documentation)
4. [Database Schema](#database-schema)
5. [Algorithm Details](#algorithm-details)
6. [Security Considerations](#security-considerations)
7. [Performance Optimization](#performance-optimization)

---

## Architecture Overview

### High-Level Architecture

```
┌─────────────┐
│   Browser   │
│  (Client)   │
└──────┬──────┘
       │ HTTP/HTTPS
       ▼
┌─────────────────────────────────┐
│      Flask Application          │
│  ┌───────────────────────────┐  │
│  │   Controllers (Routes)    │  │
│  └───────────┬───────────────┘  │
│              │                   │
│  ┌───────────▼───────────────┐  │
│  │   Models (Business Logic) │  │
│  │   - Resume                │  │
│  │   - Analyzer              │  │
│  └───────────┬───────────────┘  │
│              │                   │
│  ┌───────────▼───────────────┐  │
│  │   Views (Templates)       │  │
│  └───────────────────────────┘  │
└─────────────────────────────────┘
       │
       ▼
┌─────────────────┐
│  File System    │
│  (PDF Storage)  │
└─────────────────┘
```

---

## MVC Structure

### Model Layer (`app/models/`)

**Resume Model** (`resume.py`)
- Handles PDF text extraction
- Extracts contact information
- Data representation

**Analyzer Model** (`analyzer.py`)
- Skill extraction algorithm
- Keyword matching logic
- ATS score calculation
- Recommendation generation

### Controller Layer (`app/controllers/`)

**Resume Controller** (`resume_controller.py`)
- Route: `/` - Main page
- Route: `/upload` - Resume upload and analysis
- Route: `/analyze` - Re-analysis endpoint
- Route: `/export/<format>` - Report export

### View Layer (`app/templates/`)

**Templates**
- `index.html` - Main application interface

**Static Assets** (`app/static/`)
- `css/style.css` - Styling
- `js/main.js` - Frontend logic

---

## API Documentation

### POST /upload

Upload and analyze resume.

**Request:**
- Content-Type: `multipart/form-data`
- Body:
  - `resume`: PDF file (required)
  - `job_description`: Text (optional)

**Response:**
```json
{
  "success": true,
  "filename": "20240101_120000_resume.pdf",
  "contact": {
    "email": "john@example.com",
    "phone": "(555) 123-4567"
  },
  "skills": {
    "all_skills": ["python", "javascript", "react"],
    "by_category": {
      "programming": ["python", "javascript"],
      "web": ["react"]
    },
    "count": 3
  },
  "ats_score": {
    "score": 85.5,
    "grade": "A (Very Good)",
    "feedback": ["Skills Match: 90% (36/40 points)", ...]
  },
  "keyword_match": {
    "matched_keywords": ["python", "experience", "developed"],
    "missing_keywords": ["docker", "kubernetes"],
    "match_percentage": 75.5
  },
  "recommendations": [
    {
      "type": "warning",
      "title": "Add Missing Keywords",
      "description": "Include these keywords: docker, kubernetes"
    }
  ]
}
```

**Error Response:**
```json
{
  "error": "Error message"
}
```

### POST /analyze

Re-analyze with different job description.

**Request:**
```json
{
  "resume_text": "Resume content...",
  "job_description": "Job description..."
}
```

**Response:** Same as `/upload`

---

## Algorithm Details

### 1. Skill Extraction Algorithm

**Process:**
1. Convert resume text to lowercase
2. Iterate through skill database (8 categories)
3. Search for each skill in text
4. Group found skills by category
5. Remove duplicates

**Skill Categories:**
- Programming Languages
- Web Technologies
- Databases
- Cloud Platforms
- Data Science
- Development Tools
- Mobile Development
- Other Technical Skills

**Complexity:** O(n × m) where n = skills in database, m = text length

### 2. Keyword Matching Algorithm

**Process:**
1. Tokenize resume and job description
2. Convert to lowercase
3. Remove stop words (common words like "the", "a", "is")
4. Calculate intersection (matched keywords)
5. Calculate difference (missing keywords)
6. Compute match percentage

**Formula:**
```
Match % = (Matched Keywords / Total Job Keywords) × 100
```

### 3. ATS Score Calculation

**Components:**

**A. Skills Match (40 points)**
```
Score = (Matched Skills / Required Skills) × 40
```

**B. Keyword Match (30 points)**
```
Score = Match Percentage × 0.3
```

**C. Resume Completeness (30 points)**
- Email present: +5 points
- Phone present: +5 points
- Experience section: +10 points
- Education section: +5 points
- Projects mentioned: +5 points

**Total Score:**
```
ATS Score = Skills Score + Keyword Score + Completeness Score
```

**Grade Assignment:**
- 90-100: A+ (Excellent)
- 80-89: A (Very Good)
- 70-79: B (Good)
- 60-69: C (Average)
- 50-59: D (Below Average)
- 0-49: F (Poor)

### 4. Recommendation Engine

**Rules:**
1. If score < 70 → Critical: Improve ATS Score
2. If missing keywords exist → Warning: Add Missing Keywords
3. If skills < 5 → Warning: Add More Skills
4. Always suggest: Use Action Verbs
5. Always suggest: Quantify Achievements
6. Always suggest: Tailor for Each Job

---

## Security Considerations

### 1. File Upload Security

**Implemented:**
- File type validation (PDF only)
- File size limit (16MB)
- Secure filename generation
- Timestamp-based naming

**Recommendations:**
- Scan uploaded files for malware
- Implement rate limiting
- Add user authentication
- Use cloud storage (S3) for production

### 2. Input Validation

**Implemented:**
- File extension checking
- Content-Type validation

**Recommendations:**
- Sanitize job description input
- Validate PDF structure
- Implement CSRF protection

### 3. Data Privacy

**Current:**
- Files stored locally
- No database storage of personal info

**Recommendations:**
- Auto-delete uploaded files after analysis
- Encrypt stored files
- Add privacy policy
- GDPR compliance for EU users

---

## Performance Optimization

### Current Optimizations

1. **PDF Processing:**
   - Primary: pdfplumber (faster)
   - Fallback: PyPDF2 (compatibility)

2. **Text Processing:**
   - Lowercase conversion once
   - Set operations for keyword matching
   - Limited missing keywords to top 20

3. **Frontend:**
   - CSS animations (GPU accelerated)
   - Lazy loading of results
   - Minimal JavaScript libraries

### Future Optimizations

1. **Caching:**
   - Cache skill database
   - Cache processed resumes
   - Redis for session storage

2. **Async Processing:**
   - Celery for background tasks
   - WebSocket for real-time updates
   - Queue system for batch processing

3. **Database:**
   - Store analysis results
   - Index frequently accessed data
   - Use connection pooling

4. **CDN:**
   - Serve static assets from CDN
   - Image optimization
   - Minify CSS/JS

---

## Testing Strategy

### Unit Tests

**Models:**
- Test skill extraction accuracy
- Test keyword matching logic
- Test ATS score calculation
- Test recommendation generation

**Controllers:**
- Test route responses
- Test file upload handling
- Test error handling

### Integration Tests

- End-to-end resume upload
- API endpoint testing
- Database operations

### Performance Tests

- Load testing (concurrent uploads)
- PDF processing speed
- Memory usage monitoring

---

## Deployment Checklist

### Pre-Deployment

- [ ] Update SECRET_KEY
- [ ] Set DEBUG=False
- [ ] Configure production database
- [ ] Set up file storage (S3/Azure Blob)
- [ ] Configure environment variables
- [ ] Set up logging
- [ ] Enable HTTPS
- [ ] Configure CORS if needed

### Post-Deployment

- [ ] Test all endpoints
- [ ] Monitor error logs
- [ ] Check performance metrics
- [ ] Set up backup system
- [ ] Configure monitoring (New Relic, Datadog)
- [ ] Set up alerts

---

## Maintenance

### Regular Tasks

**Daily:**
- Monitor error logs
- Check disk space (uploads folder)

**Weekly:**
- Review performance metrics
- Update skill database if needed

**Monthly:**
- Update dependencies
- Security audit
- Backup database

---

## Troubleshooting Guide

### Common Issues

**Issue: PDF text extraction fails**
- Cause: Scanned PDF (image-based)
- Solution: Implement OCR (Tesseract)

**Issue: Low ATS scores**
- Cause: Limited skill database
- Solution: Expand skill categories

**Issue: Slow processing**
- Cause: Large PDF files
- Solution: Implement async processing

---

## Contributing Guidelines

### Code Style

- Follow PEP 8 for Python
- Use meaningful variable names
- Add docstrings to functions
- Comment complex logic

### Git Workflow

1. Create feature branch
2. Make changes
3. Write tests
4. Update documentation
5. Submit pull request

### Testing Requirements

- All new features must have tests
- Maintain >80% code coverage
- Pass all existing tests

---

## Future Roadmap

### Phase 1 (MVP) ✅
- PDF upload
- Skill extraction
- ATS scoring
- Basic recommendations

### Phase 2 (Enhancement)
- User authentication
- Resume history
- Multiple resume comparison
- Advanced analytics

### Phase 3 (AI Enhancement)
- GPT integration for better recommendations
- Resume rewriting suggestions
- Interview question generation
- Salary estimation

### Phase 4 (Enterprise)
- Multi-user support
- Team collaboration
- API for third-party integration
- White-label solution

---

## Support & Resources

### Documentation
- Flask: https://flask.palletsprojects.com/
- spaCy: https://spacy.io/
- PyPDF2: https://pypdf2.readthedocs.io/

### Community
- GitHub Issues
- Stack Overflow
- Reddit: r/flask, r/Python

---

**Last Updated:** 2024
**Version:** 1.0.0
**Maintainer:** Your Name
