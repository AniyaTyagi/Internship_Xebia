from flask import Flask
import os

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'your-secret-key-here-change-in-production'
    app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(__file__), 'static', 'uploads')
    app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
    
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    from app.controllers import resume_controller
    app.register_blueprint(resume_controller.bp)
    
    return app
