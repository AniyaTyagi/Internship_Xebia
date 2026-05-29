import re
import json
from collections import Counter
import os

class Analyzer:
    def __init__(self):
        self.technical_skills = self._load_skills()
        self.common_keywords = ['experience', 'project', 'developed', 'managed', 'led', 
                                'created', 'designed', 'implemented', 'achieved', 'improved']
    
    def _load_skills(self):
        """Load technical skills database"""
        return {
            'programming': ['python', 'java', 'javascript', 'c++', 'c#', 'ruby', 'php', 
                           'swift', 'kotlin', 'go', 'rust', 'typescript', 'scala', 'r'],
            'web': ['html', 'css', 'react', 'angular', 'vue', 'nodejs', 'express', 
                   'django', 'flask', 'spring', 'asp.net', 'jquery', 'bootstrap', 'tailwind'],
            'database': ['sql', 'mysql', 'postgresql', 'mongodb', 'oracle', 'redis', 
                        'cassandra', 'dynamodb', 'sqlite', 'mariadb'],
            'cloud': ['aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 
                     'terraform', 'ansible', 'heroku', 'digitalocean'],
            'data_science': ['machine learning', 'deep learning', 'tensorflow', 'pytorch', 
                            'scikit-learn', 'pandas', 'numpy', 'matplotlib', 'nlp', 'opencv'],
            'tools': ['git', 'github', 'gitlab', 'jira', 'confluence', 'slack', 
                     'postman', 'swagger', 'linux', 'bash', 'powershell'],
            'mobile': ['android', 'ios', 'react native', 'flutter', 'xamarin', 'ionic'],
            'other': ['agile', 'scrum', 'devops', 'ci/cd', 'rest api', 'graphql', 
                     'microservices', 'testing', 'debugging', 'problem solving']
        }
    
    def extract_skills(self, text):
        """Extract technical skills from resume text"""
        text_lower = text.lower()
        found_skills = []
        skill_categories = {}
        
        for category, skills in self.technical_skills.items():
            category_skills = []
            for skill in skills:
                if skill.lower() in text_lower:
                    found_skills.append(skill)
                    category_skills.append(skill)
            if category_skills:
                skill_categories[category] = category_skills
        
        return {
            'all_skills': list(set(found_skills)),
            'by_category': skill_categories,
            'count': len(set(found_skills))
        }
    
    def match_keywords(self, resume_text, job_description):
        """Match keywords between resume and job description"""
        resume_words = set(re.findall(r'\b\w+\b', resume_text.lower()))
        job_words = set(re.findall(r'\b\w+\b', job_description.lower()))
        
        # Remove common stop words
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 
                     'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'be', 
                     'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 
                     'would', 'should', 'could', 'may', 'might', 'must', 'can', 'this', 
                     'that', 'these', 'those', 'i', 'you', 'he', 'she', 'it', 'we', 'they'}
        
        resume_words -= stop_words
        job_words -= stop_words
        
        matched = resume_words & job_words
        missing = job_words - resume_words
        
        # Filter missing keywords (only keep meaningful ones)
        missing_filtered = [word for word in missing if len(word) > 3]
        
        return {
            'matched_keywords': list(matched),
            'missing_keywords': missing_filtered[:20],  # Top 20 missing
            'match_percentage': round(len(matched) / len(job_words) * 100, 2) if job_words else 0
        }
    
    def calculate_ats_score(self, resume_text, job_description, skills):
        """Calculate ATS (Applicant Tracking System) score"""
        score = 0
        max_score = 100
        feedback = []
        
        # Skills match (40 points)
        job_skills = self.extract_skills(job_description)
        resume_skills = skills['all_skills']
        job_skills_list = job_skills['all_skills']
        
        if job_skills_list:
            skill_match = len(set(resume_skills) & set(job_skills_list)) / len(job_skills_list)
            skill_score = skill_match * 40
            score += skill_score
            feedback.append(f"Skills Match: {round(skill_match * 100, 1)}% ({round(skill_score, 1)}/40 points)")
        else:
            score += 20
            feedback.append("Skills Match: No specific skills in job description (20/40 points)")
        
        # Keyword match (30 points)
        keyword_match = self.match_keywords(resume_text, job_description)
        keyword_score = keyword_match['match_percentage'] * 0.3
        score += keyword_score
        feedback.append(f"Keyword Match: {keyword_match['match_percentage']}% ({round(keyword_score, 1)}/30 points)")
        
        # Resume completeness (30 points)
        completeness_score = 0
        
        # Check for contact info
        if re.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', resume_text):
            completeness_score += 5
            feedback.append("✓ Email found (+5 points)")
        else:
            feedback.append("✗ Email missing")
        
        if re.search(r'[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}', resume_text):
            completeness_score += 5
            feedback.append("✓ Phone found (+5 points)")
        else:
            feedback.append("✗ Phone missing")
        
        # Check for key sections
        text_lower = resume_text.lower()
        if any(word in text_lower for word in ['experience', 'work history', 'employment']):
            completeness_score += 10
            feedback.append("✓ Experience section found (+10 points)")
        
        if any(word in text_lower for word in ['education', 'degree', 'university', 'college']):
            completeness_score += 5
            feedback.append("✓ Education section found (+5 points)")
        
        if any(word in text_lower for word in ['project', 'portfolio']):
            completeness_score += 5
            feedback.append("✓ Projects mentioned (+5 points)")
        
        score += completeness_score
        
        return {
            'score': round(score, 2),
            'grade': self._get_grade(score),
            'feedback': feedback
        }
    
    def _get_grade(self, score):
        """Convert score to grade"""
        if score >= 90:
            return 'A+ (Excellent)'
        elif score >= 80:
            return 'A (Very Good)'
        elif score >= 70:
            return 'B (Good)'
        elif score >= 60:
            return 'C (Average)'
        elif score >= 50:
            return 'D (Below Average)'
        else:
            return 'F (Poor)'
    
    def generate_recommendations(self, ats_result, missing_keywords, skills):
        """Generate AI-powered recommendations"""
        recommendations = []
        score = ats_result['score']
        
        if score < 70:
            recommendations.append({
                'type': 'critical',
                'title': 'Improve ATS Score',
                'description': 'Your resume score is below 70%. Focus on adding relevant keywords and skills.'
            })
        
        if missing_keywords:
            top_missing = missing_keywords[:10]
            recommendations.append({
                'type': 'warning',
                'title': 'Add Missing Keywords',
                'description': f'Include these keywords: {", ".join(top_missing)}'
            })
        
        if skills['count'] < 5:
            recommendations.append({
                'type': 'warning',
                'title': 'Add More Skills',
                'description': 'List at least 8-10 relevant technical skills to improve visibility.'
            })
        
        recommendations.append({
            'type': 'info',
            'title': 'Use Action Verbs',
            'description': 'Start bullet points with: Developed, Implemented, Managed, Led, Created, Designed.'
        })
        
        recommendations.append({
            'type': 'info',
            'title': 'Quantify Achievements',
            'description': 'Add metrics: "Increased efficiency by 30%" instead of "Improved efficiency".'
        })
        
        recommendations.append({
            'type': 'success',
            'title': 'Tailor for Each Job',
            'description': 'Customize your resume for each job application to match specific requirements.'
        })
        
        return recommendations
