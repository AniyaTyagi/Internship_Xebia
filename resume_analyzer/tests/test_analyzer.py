import unittest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.models.analyzer import Analyzer
from app.models.resume import Resume

class TestAnalyzer(unittest.TestCase):
    
    def setUp(self):
        self.analyzer = Analyzer()
    
    def test_skill_extraction(self):
        """Test skill extraction from text"""
        text = "I have experience with Python, JavaScript, React, and AWS cloud services."
        skills = self.analyzer.extract_skills(text)
        
        self.assertGreater(skills['count'], 0)
        self.assertIn('python', [s.lower() for s in skills['all_skills']])
        self.assertIn('javascript', [s.lower() for s in skills['all_skills']])
    
    def test_keyword_matching(self):
        """Test keyword matching between resume and job description"""
        resume_text = "Python developer with Django and Flask experience"
        job_desc = "Looking for Python developer with Django knowledge"
        
        result = self.analyzer.match_keywords(resume_text, job_desc)
        
        self.assertGreater(result['match_percentage'], 0)
        self.assertIsInstance(result['matched_keywords'], list)
        self.assertIsInstance(result['missing_keywords'], list)
    
    def test_ats_score_calculation(self):
        """Test ATS score calculation"""
        resume_text = """
        John Doe
        john@example.com
        (555) 123-4567
        
        Experience:
        Software Engineer with 5 years of experience in Python, JavaScript, React, and AWS.
        
        Education:
        Bachelor's in Computer Science
        
        Projects:
        Built multiple web applications using Django and Flask.
        """
        
        job_desc = "Looking for Software Engineer with Python and AWS experience"
        skills = self.analyzer.extract_skills(resume_text)
        
        result = self.analyzer.calculate_ats_score(resume_text, job_desc, skills)
        
        self.assertIn('score', result)
        self.assertIn('grade', result)
        self.assertIn('feedback', result)
        self.assertGreaterEqual(result['score'], 0)
        self.assertLessEqual(result['score'], 100)
    
    def test_recommendations_generation(self):
        """Test AI recommendations generation"""
        ats_result = {'score': 65, 'grade': 'C', 'feedback': []}
        missing_keywords = ['docker', 'kubernetes', 'ci/cd']
        skills = {'count': 5, 'all_skills': ['python', 'javascript'], 'by_category': {}}
        
        recommendations = self.analyzer.generate_recommendations(ats_result, missing_keywords, skills)
        
        self.assertIsInstance(recommendations, list)
        self.assertGreater(len(recommendations), 0)
        
        for rec in recommendations:
            self.assertIn('type', rec)
            self.assertIn('title', rec)
            self.assertIn('description', rec)

class TestResume(unittest.TestCase):
    
    def test_email_extraction(self):
        """Test email extraction from text"""
        resume = Resume("")
        resume.text = "Contact me at john.doe@example.com for more information"
        contact = resume.extract_contact_info()
        
        self.assertEqual(contact['email'], 'john.doe@example.com')
    
    def test_phone_extraction(self):
        """Test phone extraction from text"""
        resume = Resume("")
        resume.text = "Call me at (555) 123-4567 or 555-987-6543"
        contact = resume.extract_contact_info()
        
        self.assertIn('555', contact['phone'])

if __name__ == '__main__':
    unittest.main()
