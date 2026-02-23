from flask import Flask
from flask_cors import CORS
from config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    Config.init_app(app)
    
    # Enable CORS
    CORS(app)
    
    # Register blueprints
    from app.routes import resume_routes, analysis_routes, enhancement_routes
    
    app.register_blueprint(resume_routes.bp)
    app.register_blueprint(analysis_routes.bp)
    app.register_blueprint(enhancement_routes.bp)
    
    @app.route('/health')
    def health():
        return {'status': 'healthy', 'message': 'AI Resume Enhancer API is running'}
    
    return app