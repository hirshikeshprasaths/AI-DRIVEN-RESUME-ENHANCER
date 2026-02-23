from flask import Blueprint, request, jsonify
from app.services.gemini_service import GeminiService
from app.routes.resume_routes import resumes_storage

bp = Blueprint('enhancement', __name__, url_prefix='/api/enhancement')

@bp.route('/<resume_id>', methods=['POST'])
def generate_enhancements(resume_id):
    """Generate enhancement suggestions for a resume"""
    if resume_id not in resumes_storage:
        return jsonify({'error': 'Resume not found'}), 404
    
    resume = resumes_storage[resume_id]
    
    try:
        gemini_service = GeminiService()
        enhancement_result = gemini_service.generate_enhancements(resume['content'])
        
        # Store enhancement results
        resume['enhancements'] = enhancement_result
        
        return jsonify({
            'resume_id': resume_id,
            'enhancements': enhancement_result
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Enhancement generation failed: {str(e)}'}), 500

@bp.route('/<resume_id>', methods=['GET'])
def get_enhancements(resume_id):
    """Get existing enhancements for a resume"""
    if resume_id not in resumes_storage:
        return jsonify({'error': 'Resume not found'}), 404
    
    resume = resumes_storage[resume_id]
    
    if resume['enhancements'] is None:
        return jsonify({'error': 'No enhancements found. Please generate enhancements first.'}), 404
    
    return jsonify({
        'resume_id': resume_id,
        'enhancements': resume['enhancements']
    }), 200