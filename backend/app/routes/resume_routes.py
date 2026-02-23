from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename
import os
from config import Config
from app.services.document_parser import DocumentParser
import uuid
from datetime import datetime

bp = Blueprint('resume', __name__, url_prefix='/api/resume')

# In-memory storage (replace with database in production)
resumes_storage = {}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in Config.ALLOWED_EXTENSIONS

@bp.route('/upload', methods=['POST'])
def upload_resume():
    """Upload and parse a resume file"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type. Allowed: PDF, DOCX, TXT'}), 400
    
    try:
        # Generate unique ID and save file
        resume_id = str(uuid.uuid4())
        filename = secure_filename(file.filename)
        file_path = os.path.join(Config.UPLOAD_FOLDER, f"{resume_id}_{filename}")
        file.save(file_path)
        
        # Parse the document
        parsed_text = DocumentParser.parse_file(file_path)
        
        # Store resume data
        resume_data = {
            'id': resume_id,
            'filename': filename,
            'file_path': file_path,
            'content': parsed_text,
            'uploaded_at': datetime.now().isoformat(),
            'analysis': None,
            'enhancements': None
        }
        resumes_storage[resume_id] = resume_data
        
        return jsonify({
            'id': resume_id,
            'filename': filename,
            'content': parsed_text,
            'message': 'Resume uploaded and parsed successfully'
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/<resume_id>', methods=['GET'])
def get_resume(resume_id):
    """Get resume by ID"""
    if resume_id not in resumes_storage:
        return jsonify({'error': 'Resume not found'}), 404
    
    resume = resumes_storage[resume_id]
    return jsonify({
        'id': resume['id'],
        'filename': resume['filename'],
        'content': resume['content'],
        'uploaded_at': resume['uploaded_at']
    }), 200

@bp.route('/<resume_id>', methods=['DELETE'])
def delete_resume(resume_id):
    """Delete a resume"""
    if resume_id not in resumes_storage:
        return jsonify({'error': 'Resume not found'}), 404
    
    resume = resumes_storage[resume_id]
    
    # Delete file
    try:
        if os.path.exists(resume['file_path']):
            os.remove(resume['file_path'])
    except Exception as e:
        print(f"Error deleting file: {e}")
    
    # Remove from storage
    del resumes_storage[resume_id]
    
    return jsonify({'message': 'Resume deleted successfully'}), 200

@bp.route('/list', methods=['GET'])
def list_resumes():
    """List all resumes"""
    resumes = [
        {
            'id': r['id'],
            'filename': r['filename'],
            'uploaded_at': r['uploaded_at'],
            'has_analysis': r['analysis'] is not None
        }
        for r in resumes_storage.values()
    ]
    return jsonify({'resumes': resumes}), 200