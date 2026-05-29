# Setup Instructions - AI Resume Analyzer

## Quick Start Guide

Follow these steps to get the Resume Analyzer up and running on your local machine.

---

## Prerequisites

Before you begin, ensure you have the following installed:

1. **Python 3.8 or higher**
   - Download from: https://www.python.org/downloads/
   - Verify installation: `python --version`

2. **pip (Python Package Manager)**
   - Usually comes with Python
   - Verify: `pip --version`

3. **Git** (optional, for cloning)
   - Download from: https://git-scm.com/downloads

---

## Installation Steps

### Step 1: Get the Project

**Option A: Clone from GitHub**
```bash
git clone <your-repository-url>
cd resume_analyzer
```

**Option B: Download ZIP**
- Download and extract the project folder
- Open terminal/command prompt in the project directory

---

### Step 2: Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

---

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Flask (web framework)
- PyPDF2 & pdfplumber (PDF processing)
- spaCy (NLP)
- scikit-learn (ML utilities)
- And other required packages

---

### Step 4: Download NLP Model

```bash
python -m spacy download en_core_web_sm
```

This downloads the English language model for spaCy (required for text processing).

---

### Step 5: Configure Environment (Optional)

Create a `.env` file in the project root:

```bash
# Copy the example file
cp .env.example .env
```

Edit `.env` with your preferred settings (or use defaults).

---

### Step 6: Run the Application

```bash
python run.py
```

You should see output like:
```
 * Running on http://127.0.0.1:5000
 * Running on http://0.0.0.0:5000
```

---

### Step 7: Access the Application

Open your web browser and navigate to:
```
http://localhost:5000
```

---

## Testing the Application

### Test with Sample Data

1. **Prepare a Test Resume:**
   - Use your own resume in PDF format
   - Or create a sample resume PDF

2. **Get a Job Description:**
   - Copy a job posting from LinkedIn, Indeed, etc.
   - Or use sample descriptions from `data/sample_job_descriptions.txt`

3. **Upload and Analyze:**
   - Click the upload area
   - Select your PDF resume
   - Paste the job description
   - Click "Analyze Resume"

4. **Review Results:**
   - Check your ATS score
   - Review extracted skills
   - See keyword matches
   - Read AI recommendations

---

## Troubleshooting

### Issue: "Module not found" error
**Solution:**
```bash
pip install -r requirements.txt --upgrade
```

### Issue: "spaCy model not found"
**Solution:**
```bash
python -m spacy download en_core_web_sm
```

### Issue: "Port already in use"
**Solution:**
Change the port in `run.py`:
```python
app.run(debug=True, port=5001)  # Use different port
```

### Issue: PDF upload fails
**Solution:**
- Ensure PDF is not corrupted
- Check file size (max 16MB)
- Verify PDF contains extractable text (not scanned image)

### Issue: Virtual environment not activating
**Solution (Windows):**
```bash
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## Project Structure Overview

```
resume_analyzer/
├── app/                    # Main application package
│   ├── controllers/       # Route handlers (MVC)
│   ├── models/           # Business logic (MVC)
│   ├── static/           # CSS, JS, uploads
│   └── templates/        # HTML templates
├── data/                 # Sample data files
├── requirements.txt      # Python dependencies
├── run.py               # Application entry point
└── README.md            # Documentation
```

---

## Development Tips

### Running in Debug Mode
Debug mode is enabled by default. It provides:
- Auto-reload on code changes
- Detailed error messages
- Interactive debugger

### Viewing Logs
Check the terminal where you ran `python run.py` for logs.

### Making Changes
1. Edit files in `app/` directory
2. Save changes
3. Flask will auto-reload (in debug mode)
4. Refresh browser to see changes

---

## Next Steps

### Customize the Application

1. **Add More Skills:**
   - Edit `app/models/analyzer.py`
   - Update `_load_skills()` method

2. **Modify Scoring:**
   - Edit `calculate_ats_score()` in `app/models/analyzer.py`

3. **Change UI Theme:**
   - Edit `app/static/css/style.css`
   - Modify color variables in `:root`

4. **Add Features:**
   - Create new routes in `app/controllers/`
   - Add models in `app/models/`
   - Update templates in `app/templates/`

---

## Deployment

### Deploy to Heroku (Free)

1. Install Heroku CLI
2. Create `Procfile`:
   ```
   web: python run.py
   ```
3. Deploy:
   ```bash
   heroku create your-app-name
   git push heroku main
   ```

### Deploy to PythonAnywhere (Free)

1. Sign up at pythonanywhere.com
2. Upload project files
3. Configure web app
4. Set working directory and WSGI file

---

## Getting Help

- **Documentation:** See README.md
- **Issues:** Check GitHub Issues
- **Community:** Stack Overflow with tag `flask`

---

## Success Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created and activated
- [ ] Dependencies installed
- [ ] spaCy model downloaded
- [ ] Application runs without errors
- [ ] Can access http://localhost:5000
- [ ] Successfully uploaded and analyzed a resume
- [ ] Received ATS score and recommendations

---

**Congratulations! Your AI Resume Analyzer is ready to use! 🎉**

For portfolio/GitHub:
1. Push to GitHub with good README
2. Add screenshots to README
3. Deploy to Heroku/PythonAnywhere
4. Add live demo link to README
5. Share on LinkedIn with #buildinpublic

---

**Need Help?**
- Read the full README.md
- Check troubleshooting section
- Review Flask documentation
- Ask in developer communities
