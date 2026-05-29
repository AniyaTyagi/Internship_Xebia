# AI-Based Resume Analyzer

A professional AI-powered resume analyzer that helps job seekers optimize their resumes for Applicant Tracking Systems (ATS). Built with Flask, Python, and modern web technologies.

![Resume Analyzer](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🚀 Features

- **PDF Resume Upload** - Upload resumes in PDF format
- **AI-Powered Skill Extraction** - Automatically detect technical skills across multiple categories
- **Keyword Matching** - Compare resume with job descriptions
- **ATS Score Calculation** - Get a comprehensive score (0-100) with detailed feedback
- **Missing Keywords Detection** - Identify important keywords missing from your resume
- **AI Recommendations** - Receive personalized suggestions to improve your resume
- **Analytics Dashboard** - Visual representation of your resume analysis
- **Export Reports** - Download analysis results in JSON format
- **Modern UI** - Beautiful, responsive design with smooth animations
- **Contact Extraction** - Automatically extract email and phone numbers

## 📋 Tech Stack

### Backend
- **Flask** - Python web framework (MVC architecture)
- **PyPDF2 & pdfplumber** - PDF text extraction
- **spaCy** - Natural Language Processing
- **scikit-learn** - Machine learning utilities
- **NLTK** - Text processing

### Frontend
- **HTML5/CSS3** - Modern responsive design
- **JavaScript (ES6+)** - Interactive functionality
- **Chart.js** - Data visualization
- **Font Awesome** - Icons

### Database
- **SQLite** - Lightweight database (can be extended)

## 📁 Project Structure

```
resume_analyzer/
├── app/
│   ├── __init__.py              # Flask app initialization
│   ├── controllers/             # Controllers (MVC)
│   │   ├── __init__.py
│   │   └── resume_controller.py # Main route handlers
│   ├── models/                  # Models (MVC)
│   │   ├── __init__.py
│   │   ├── resume.py           # Resume data model
│   │   └── analyzer.py         # AI analysis logic
│   ├── views/                   # Views (MVC)
│   ├── static/                  # Static files
│   │   ├── css/
│   │   │   └── style.css       # Styling
│   │   ├── js/
│   │   │   └── main.js         # Frontend logic
│   │   └── uploads/            # Uploaded resumes
│   └── templates/
│       └── index.html          # Main template
├── data/                        # Sample data
├── tests/                       # Unit tests
├── requirements.txt             # Python dependencies
├── run.py                       # Application entry point
└── README.md                    # Documentation
```

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Step 1: Clone the Repository
```bash
git clone <your-repo-url>
cd resume_analyzer
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Download spaCy Model
```bash
python -m spacy download en_core_web_sm
```

### Step 5: Run the Application
```bash
python run.py
```

The application will be available at: `http://localhost:5000`

## 📖 Usage Guide

### 1. Upload Resume
- Click on the upload area or drag & drop your PDF resume
- Only PDF files are supported (max 16MB)

### 2. Add Job Description (Optional)
- Paste the job description you're applying for
- This helps match your resume against specific requirements

### 3. Analyze
- Click "Analyze Resume" button
- Wait for AI processing (usually 2-5 seconds)

### 4. Review Results
- **ATS Score**: Overall score with grade (A+ to F)
- **Skills**: Extracted technical skills by category
- **Keywords**: Match percentage and missing keywords
- **Recommendations**: AI-powered suggestions
- **Contact Info**: Extracted email and phone

### 5. Export Report
- Download JSON report for future reference
- Print the analysis
- Analyze another resume

## 🎯 ATS Scoring System

The ATS score is calculated based on:

1. **Skills Match (40 points)**
   - Compares your skills with job requirements
   - Covers 8+ technical categories

2. **Keyword Match (30 points)**
   - Analyzes keyword overlap with job description
   - Identifies missing important terms

3. **Resume Completeness (30 points)**
   - Contact information (10 points)
   - Experience section (10 points)
   - Education section (5 points)
   - Projects mentioned (5 points)

### Score Grades
- **90-100**: A+ (Excellent)
- **80-89**: A (Very Good)
- **70-79**: B (Good)
- **60-69**: C (Average)
- **50-59**: D (Below Average)
- **0-49**: F (Poor)

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the root directory:

```env
SECRET_KEY=your-secret-key-here
UPLOAD_FOLDER=app/static/uploads
MAX_CONTENT_LENGTH=16777216
DEBUG=True
```

### Customization

#### Add More Skills
Edit `app/models/analyzer.py` and update the `_load_skills()` method:

```python
def _load_skills(self):
    return {
        'your_category': ['skill1', 'skill2', ...],
        # Add more categories
    }
```

#### Adjust Scoring Weights
Modify the `calculate_ats_score()` method in `app/models/analyzer.py`

## 🧪 Testing

Run unit tests:
```bash
python -m pytest tests/
```

## 📊 Sample Data

Sample resumes and job descriptions are available in the `data/` folder for testing.

## 🚀 Deployment

### Deploy to Heroku
```bash
heroku create your-app-name
git push heroku main
```

### Deploy to AWS/Azure
- Use Elastic Beanstalk (AWS) or App Service (Azure)
- Configure environment variables
- Set up file storage (S3/Blob Storage)

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your Profile](https://linkedin.com/in/yourprofile)
- Portfolio: [yourwebsite.com](https://yourwebsite.com)

## 🙏 Acknowledgments

- Flask documentation
- spaCy NLP library
- Chart.js for visualizations
- Font Awesome for icons

## 📧 Contact

For questions or feedback, please reach out:
- Email: your.email@example.com
- Issues: [GitHub Issues](https://github.com/yourusername/resume-analyzer/issues)

## 🎓 Use Cases

Perfect for:
- **Job Seekers** - Optimize resumes for ATS systems
- **Career Counselors** - Help clients improve resumes
- **Recruiters** - Quick resume screening
- **Students** - Learn resume best practices
- **Portfolio Projects** - Showcase AI/ML skills

## 🌟 Future Enhancements

- [ ] Multi-language support
- [ ] Resume templates
- [ ] LinkedIn profile import
- [ ] Cover letter analysis
- [ ] Job matching recommendations
- [ ] User authentication
- [ ] Resume history tracking
- [ ] Batch processing
- [ ] API endpoints
- [ ] Mobile app

---

**Made with ❤️ for job seekers worldwide**
