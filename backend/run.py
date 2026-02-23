from app import create_app
import os

app = create_app()

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8000))
    print(f"\n{'='*60}")
    print(f"🚀 AI Resume Enhancer Backend Starting...")
    print(f"📡 Server will be available at: http://localhost:{port}")
    print(f"💚 Health check: http://localhost:{port}/health")
    print(f"{'='*60}\n")
    app.run(host='127.0.0.1', port=port, debug=True, use_reloader=False)