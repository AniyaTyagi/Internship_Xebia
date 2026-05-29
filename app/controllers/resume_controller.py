from flask import Blueprint, render_template, request, jsonify, send_file, current_app
from werkzeug.utils import secure_filename
import os
import json
from datetime import datetime
from app.models.resume import Resume
from app.models.analyzer import Analyzer

bp = Blueprint('main', __name__)

ALLOWED_EXTENSIONS = {'pdf'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@bp.route('/')
def index():
    """Render main page"""
    return render_template('index.html')

@bp.route('/upload', methods=['POST'])
def upload_resume():
    """Handle resume upload and analysis"""
    try:
        if 'resume' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['resume']
        job_description = request.form.get('job_description', '')
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Only PDF files are allowed'}), 400
        
        # Save file
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"{timestamp}_{filename}"
        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Process resume
        resume = Resume(filepath)
        resume_text = resume.extract_text()
        resume.extract_contact_info()
        
        # Analyze resume
        analyzer = Analyzer()
        skills = analyzer.extract_skills(resume_text)
        
        # Calculate ATS score
        ats_result = analyzer.calculate_ats_score(resume_text, job_description, skills)
        
        # Keyword matching
        keyword_match = analyzer.match_keywords(resume_text, job_description)
        
        # Generate recommendations
        recommendations = analyzer.generate_recommendations(
            ats_result, 
            keyword_match['missing_keywords'], 
            skills
        )
        
        # Prepare response
        response = {
            'success': True,
            'filename': filename,
            'contact': {
                'email': resume.email,
                'phone': resume.phone
            },
            'skills': skills,
            'ats_score': ats_result,
            'keyword_match': keyword_match,
            'recommendations': recommendations,
            'resume_text': resume_text[:500] + '...' if len(resume_text) > 500 else resume_text
        }
        
        return jsonify(response)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/analyze', methods=['POST'])
def analyze():
    """Analyze resume with job description"""
    try:
        data = request.get_json()
        resume_text = data.get('resume_text', '')
        job_description = data.get('job_description', '')
        
        if not resume_text or not job_description:
            return jsonify({'error': 'Resume text and job description are required'}), 400
        
        analyzer = Analyzer()
        skills = analyzer.extract_skills(resume_text)
        ats_result = analyzer.calculate_ats_score(resume_text, job_description, skills)
        keyword_match = analyzer.match_keywords(resume_text, job_description)
        recommendations = analyzer.generate_recommendations(
            ats_result, 
            keyword_match['missing_keywords'], 
            skills
        )
        
        response = {
            'success': True,
            'skills': skills,
            'ats_score': ats_result,
            'keyword_match': keyword_match,
            'recommendations': recommendations
        }
        
        return jsonify(response)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/export/<format>')
def export_report(format):
    """Export analysis report"""
    try:
        # Get data from session or request
        data = request.args.get('data')
        
        if format == 'json':
            return jsonify(json.loads(data))
        
        return jsonify({'error': 'Format not supported'}), 400
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
