from flask import Blueprint, request, jsonify
from app.services.gemini_service import GeminiService
from app.routes.resume_routes import resumes_storage

bp = Blueprint('analysis', __name__, url_prefix='/api/analysis')

@bp.route('/<resume_id>', methods=['POST'])
def analyze_resume(resume_id):
    """Analyze a resume using Gemini AI"""
    if resume_id not in resumes_storage:
        return jsonify({'error': 'Resume not found'}), 404
    
    resume = resumes_storage[resume_id]
    
    try:
        gemini_service = GeminiService()
        analysis_result = gemini_service.analyze_resume(resume['content'])
        
        # Store analysis results
        resume['analysis'] = analysis_result
        
        return jsonify({
            'resume_id': resume_id,
            'analysis': analysis_result
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Analysis failed: {str(e)}'}), 500

@bp.route('/<resume_id>', methods=['GET'])
def get_analysis(resume_id):
    """Get existing analysis for a resume"""
    if resume_id not in resumes_storage:
        return jsonify({'error': 'Resume not found'}), 404
    
    resume = resumes_storage[resume_id]
    
    if resume['analysis'] is None:
        return jsonify({'error': 'No analysis found. Please run analysis first.'}), 404
    
    return jsonify({
        'resume_id': resume_id,
        'analysis': resume['analysis']
    }), 200