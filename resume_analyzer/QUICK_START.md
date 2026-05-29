# 🚀 QUICK START GUIDE - AI Resume Analyzer

## ⚡ 60-Second Setup

### Windows:
```bash
cd resume_analyzer
setup.bat
```

### Mac/Linux:
```bash
cd resume_analyzer
chmod +x setup.sh
./setup.sh
```

### Manual (All Platforms):
```bash
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # Mac/Linux
pip install -r requirements.txt
python -m spacy download en_core_web_sm
python run.py
```

**Open:** http://localhost:5000

---

## 📁 File Structure (What's Where)

```
resume_analyzer/
├── run.py                    ← START HERE (run this file)
├── requirements.txt          ← Dependencies
├── README.md                 ← Main documentation
├── SETUP.md                  ← Detailed setup guide
├── PROJECT_SUMMARY.md        ← Complete overview
│
├── app/                      ← Main application
│   ├── __init__.py          ← Flask initialization
│   ├── controllers/         ← Routes (MVC)
│   │   └── resume_controller.py
│   ├── models/              ← Business logic (MVC)
│   │   ├── resume.py        ← Resume handling
│   │   └── analyzer.py      ← AI analysis
│   ├── templates/           ← HTML (MVC)
│   │   └── index.html
│   └── static/              ← CSS, JS, uploads
│       ├── css/style.css
│       └── js/main.js
│
├── tests/                    ← Unit tests
├── data/                     ← Sample data & guides
└── setup.bat/setup.sh       ← Auto-setup scripts
```

---

## 🎯 How to Use

### Step 1: Start Application
```bash
python run.py
```

### Step 2: Open Browser
Navigate to: `http://localhost:5000`

### Step 3: Upload Resume
- Click upload area or drag & drop PDF
- Paste job description (optional)
- Click "Analyze Resume"

### Step 4: Review Results
- ATS Score (0-100)
- Extracted Skills
- Missing Keywords
- AI Recommendations

### Step 5: Export (Optional)
- Download JSON report
- Print analysis
- Analyze another resume

---

## 🔧 Common Commands

### Run Application
```bash
python run.py
```

### Run Tests
```bash
python -m pytest tests/
# or
python -m unittest tests/test_analyzer.py
```

### Install New Package
```bash
pip install package-name
pip freeze > requirements.txt
```

### Activate Virtual Environment
```bash
venv\Scripts\activate          # Windows
source venv/bin/activate       # Mac/Linux
```

### Deactivate Virtual Environment
```bash
deactivate
```

---

## 📝 Key Files to Customize

### Add More Skills
**File:** `app/models/analyzer.py`
**Method:** `_load_skills()`
```python
def _load_skills(self):
    return {
        'your_category': ['skill1', 'skill2'],
        # Add more here
    }
```

### Change UI Colors
**File:** `app/static/css/style.css`
**Section:** `:root` variables
```css
:root {
    --primary: #6366f1;  /* Change this */
    --secondary: #8b5cf6; /* And this */
}
```

### Modify Scoring
**File:** `app/models/analyzer.py`
**Method:** `calculate_ats_score()`

### Add New Route
**File:** `app/controllers/resume_controller.py`
```python
@bp.route('/your-route')
def your_function():
    return render_template('your_template.html')
```

---

## 🐛 Troubleshooting

### Error: "Module not found"
```bash
pip install -r requirements.txt
```

### Error: "spaCy model not found"
```bash
python -m spacy download en_core_web_sm
```

### Error: "Port already in use"
**Solution:** Change port in `run.py`:
```python
app.run(debug=True, port=5001)
```

### Error: "PDF upload fails"
- Check file is PDF format
- Ensure file size < 16MB
- Verify PDF contains text (not scanned image)

### Error: "Virtual environment not activating" (Windows)
```bash
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## 📚 Documentation Files

| File | Purpose |
|------|---------|
| README.md | Main documentation |
| SETUP.md | Detailed setup instructions |
| DOCUMENTATION.md | Technical architecture |
| PORTFOLIO.md | Portfolio showcase guide |
| PROJECT_SUMMARY.md | Complete overview |
| RESUME_GUIDE.md | Resume best practices |
| THIS FILE | Quick reference |

---

## 🚀 Deployment Quick Guide

### Heroku
```bash
# Install Heroku CLI first
heroku login
heroku create your-app-name
git init
git add .
git commit -m "Initial commit"
git push heroku main
heroku open
```

### PythonAnywhere
1. Sign up at pythonanywhere.com
2. Upload files via Files tab
3. Create new web app
4. Configure WSGI file
5. Reload web app

---

## 💡 Quick Tips

### For Development
- Keep virtual environment activated
- Use `python run.py` to test changes
- Flask auto-reloads in debug mode
- Check terminal for errors

### For Portfolio
- Deploy to Heroku (free)
- Add screenshots to README
- Create demo video
- Share on LinkedIn
- Add to resume

### For Interviews
- Explain MVC architecture
- Discuss algorithm choices
- Show live demo
- Talk about challenges
- Mention future enhancements

---

## 🎓 Learning Resources

### Flask
- Official Docs: https://flask.palletsprojects.com/
- Tutorial: https://flask.palletsprojects.com/tutorial/

### Python
- Official Docs: https://docs.python.org/
- Real Python: https://realpython.com/

### NLP
- spaCy: https://spacy.io/
- NLTK: https://www.nltk.org/

---

## ✅ Pre-Launch Checklist

Before showing to recruiters:

- [ ] Application runs without errors
- [ ] Tested with sample resume
- [ ] UI looks professional
- [ ] All features working
- [ ] Deployed to live URL
- [ ] README has screenshots
- [ ] GitHub repo is public
- [ ] Code is well-commented
- [ ] No sensitive data in code
- [ ] License file included

---

## 📊 Project Stats

- **Files:** 25+
- **Lines of Code:** 2,500+
- **Features:** 9 core features
- **Technologies:** 10+
- **Setup Time:** 5 minutes
- **Analysis Time:** 2-5 seconds

---

## 🎯 Key Features (Elevator Pitch)

"AI Resume Analyzer is a full-stack web application that uses natural 
language processing to analyze resumes and calculate ATS compatibility 
scores. It extracts skills, matches keywords, and provides personalized 
recommendations to help job seekers optimize their resumes. Built with 
Flask, Python, spaCy, and modern web technologies."

---

## 📞 Need Help?

1. Check README.md
2. Read SETUP.md
3. Review DOCUMENTATION.md
4. Search Stack Overflow
5. Check Flask documentation

---

## 🎉 You're Ready!

Your AI Resume Analyzer is:
✅ Fully functional
✅ Production-ready
✅ Portfolio-worthy
✅ Interview-ready
✅ Deployment-ready

**Now go build your career! 🚀**

---

**Quick Commands Summary:**
```bash
# Setup
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm

# Run
python run.py

# Test
python -m pytest tests/

# Deploy
git push heroku main
```

**Access:** http://localhost:5000

**That's it! Happy coding! 💻**
