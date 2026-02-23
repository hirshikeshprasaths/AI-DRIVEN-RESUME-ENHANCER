# 🚀 AI Resume Enhancer

An AI-powered application that analyzes resumes, provides ATS scores, and generates enhancement suggestions using Google's Gemini AI.

## Features

- 📄 **Resume Upload**: Support for PDF, DOCX, and TXT formats
- 📊 **ATS Score Analysis**: Comprehensive scoring with detailed breakdown
- ✨ **AI Enhancement Suggestions**: Specific improvements powered by Gemini AI
- 📈 **History Tracking**: View and manage all analyzed resumes
- 🎨 **Modern UI**: Beautiful, responsive interface built with React and Tailwind CSS

## Tech Stack

### Backend
- Python 3.8+
- Flask (REST API)
- Google Gemini AI
- PyPDF2 & python-docx (document parsing)

### Frontend
- React 18
- React Router
- Tailwind CSS
- Axios

## Quick Start

See [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed setup instructions.

### Prerequisites
- Python 3.8 or higher
- Node.js 16 or higher
- Google Gemini API key ([Get one here](https://makersuite.google.com/app/apikey))

### Installation

1. **Clone the repository**
   ```bash
   cd "AI RESUME ENHANCER"
   ```

2. **Backend Setup**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. **Configure Environment**
   - Copy `.env.example` to `.env`
   - Add your Gemini API key

4. **Frontend Setup**
   ```bash
   cd ../frontend
   npm install
   ```

5. **Run the Application**
   
   Terminal 1 (Backend):
   ```bash
   cd backend
   python run.py
   ```
   
   Terminal 2 (Frontend):
   ```bash
   cd frontend
   npm start
   ```

6. **Access the Application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:5000

## Project Structure

```
AI RESUME ENHANCER/
├── backend/
│   ├── app/
│   │   ├── routes/          # API endpoints
│   │   ├── services/        # Business logic
│   │   └── models/          # Data models
│   ├── config.py
│   ├── run.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/      # Reusable components
│   │   ├── pages/           # Page components
│   │   └── services/        # API integration
│   └── package.json
└── README.md
```

## API Endpoints

- `POST /api/resume/upload` - Upload and parse resume
- `GET /api/resume/:id` - Get resume details
- `DELETE /api/resume/:id` - Delete resume
- `GET /api/resume/list` - List all resumes
- `POST /api/analysis/:id` - Analyze resume
- `GET /api/analysis/:id` - Get analysis results
- `POST /api/enhancement/:id` - Generate enhancements
- `GET /api/enhancement/:id` - Get enhancement suggestions

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License

## Acknowledgments

- Powered by Google Gemini AI
- Built with React and Flask