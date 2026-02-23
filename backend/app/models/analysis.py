from datetime import datetime
from app import db
import json

class Analysis(db.Model):
    """Analysis model for storing AI analysis results"""
    __tablename__ = 'analyses'
    
    id = db.Column(db.Integer, primary_key=True)
    resume_id = db.Column(db.Integer, db.ForeignKey('resumes.id'), nullable=False)
    analysis_type = db.Column(db.String(50), nullable=False)  # 'general', 'ats', 'enhancement'
    
    # Scores
    overall_score = db.Column(db.Float, nullable=True)
    ats_score = db.Column(db.Float, nullable=True)
    content_score = db.Column(db.Float, nullable=True)
    formatting_score = db.Column(db.Float, nullable=True)
    keyword_score = db.Column(db.Float, nullable=True)
    
    # Analysis results (stored as JSON)
    strengths = db.Column(db.Text, nullable=True)  # JSON array
    weaknesses = db.Column(db.Text, nullable=True)  # JSON array
    suggestions = db.Column(db.Text, nullable=True)  # JSON array
    keywords = db.Column(db.Text, nullable=True)  # JSON array
    missing_keywords = db.Column(db.Text, nullable=True)  # JSON array
    
    # AI response
    ai_response = db.Column(db.Text, nullable=True)
    
    # Job description (if provided)
    job_description = db.Column(db.Text, nullable=True)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def set_json_field(self, field_name, data):
        """Set a JSON field"""
        setattr(self, field_name, json.dumps(data) if data else None)
    
    def get_json_field(self, field_name):
        """Get a JSON field"""
        value = getattr(self, field_name)
        return json.loads(value) if value else None
    
    def to_dict(self):
        """Convert analysis object to dictionary"""
        return {
            'id': self.id,
            'resume_id': self.resume_id,
            'analysis_type': self.analysis_type,
            'scores': {
                'overall': self.overall_score,
                'ats': self.ats_score,
                'content': self.content_score,
                'formatting': self.formatting_score,
                'keyword': self.keyword_score
            },
            'strengths': self.get_json_field('strengths'),
            'weaknesses': self.get_json_field('weaknesses'),
            'suggestions': self.get_json_field('suggestions'),
            'keywords': self.get_json_field('keywords'),
            'missing_keywords': self.get_json_field('missing_keywords'),
            'ai_response': self.ai_response,
            'created_at': self.created_at.isoformat()
        }
    
    def __repr__(self):
        return f'<Analysis {self.id} - {self.analysis_type}>'
