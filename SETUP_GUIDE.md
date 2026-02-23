# 📖 Setup Guide - AI Resume Enhancer

This guide will walk you through setting up the AI Resume Enhancer application on your local machine.

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+** - [Download Python](https://www.python.org/downloads/)
- **Node.js 16+** - [Download Node.js](https://nodejs.org/)
- **pip** (comes with Python)
- **npm** (comes with Node.js)
- **Google Gemini API Key** - [Get your API key](https://makersuite.google.com/app/apikey)

## Step 1: Backend Setup

### 1.1 Navigate to Backend Directory

```powershell
cd backend
```

### 1.2 Create Virtual Environment (Recommended)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 1.3 Install Python Dependencies

```powershell
pip install -r requirements.txt
```

This will install:
- Flask (Web framework)
- Flask-CORS (Cross-Origin Resource Sharing)
- google-generativeai (Gemini AI SDK)
- PyPDF2 (PDF parsing)
- python-docx (DOCX parsing)
- python-dotenv (Environment variables)

### 1.4 Configure Environment Variables

1. Copy the example environment file:
```powershell
copy .env.example .env
```

2. Edit `.env` file and add your Gemini API key:
```
GEMINI_API_KEY=your_actual_api_key_here
SECRET_KEY=your_secret_key_here
PORT=5000
```

**Important**: Never commit your `.env` file to version control!

### 1.5 Test Backend

```powershell
python run.py
```

You should see:
```
* Running on http://0.0.0.0:5000
```

Test the health endpoint:
- Open browser: http://localhost:5000/health
- Should return: `{"status": "healthy", "message": "AI Resume Enhancer API is running"}`

## Step 2: Frontend Setup

### 2.1 Open New Terminal and Navigate to Frontend

```powershell
cd frontend
```

### 2.2 Install Node Dependencies

```powershell
npm install
```

This will install:
- React and React DOM
- React Router (Navigation)
- Axios (HTTP client)
- Tailwind CSS (Styling)
- Other development dependencies

### 2.3 Start Development Server

```powershell
npm start
```

The application will automatically open in your browser at:
- http://localhost:3000

## Step 3: Verify Installation

### Backend Verification

1. Backend running on http://localhost:5000
2. Check health endpoint: http://localhost:5000/health
3. Should return healthy status

### Frontend Verification

1. Frontend running on http://localhost:3000
2. You should see the homepage with "Enhance Your Resume with AI"
3. Navigation should work (Home, Upload, History)

## Step 4: Test the Application

### Upload a Resume

1. Click "Upload Your Resume" on homepage
2. Select a PDF, DOCX, or TXT file
3. Click "Upload and Analyze"
4. You should be redirected to the analysis page

### View Analysis

1. The analysis page will show:
   - Overall ATS score
   - Score breakdown (Format, Content, Keywords, Completeness)
   - Strengths and weaknesses
   - Recommendations

### Get Enhancements

1. Click "Get Enhancement Suggestions"
2. View specific improvements
3. See action verbs and keywords to use

## Common Issues and Solutions

### Backend Issues

**Issue**: `ModuleNotFoundError: No module named 'flask'`
- **Solution**: Make sure virtual environment is activated and dependencies are installed
  ```powershell
  .\venv\Scripts\Activate.ps1
  pip install -r requirements.txt
  ```

**Issue**: `Error: GEMINI_API_KEY not found`
- **Solution**: Ensure `.env` file exists with valid API key
  ```
  GEMINI_API_KEY=your_key_here
  ```

**Issue**: Port 5000 already in use
- **Solution**: Change PORT in `.env` file or stop the conflicting process

### Frontend Issues

**Issue**: `npm install` fails
- **Solution**: Clear npm cache and retry
  ```powershell
  npm cache clean --force
  npm install
  ```

**Issue**: Cannot connect to backend
- **Solution**: 
  - Ensure backend is running on port 5000
  - Check CORS is enabled in backend
  - Verify API_BASE_URL in `frontend/src/services/api.js`

**Issue**: Tailwind CSS not working
- **Solution**: Ensure postcss and tailwind config files are present
  ```powershell
  npm install -D tailwindcss postcss autoprefixer
  ```

## Running in Production

### Backend (Production)

```powershell
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

### Frontend (Production)

```powershell
npm run build
# Serve the build folder with a static file server
```

## Environment Variables Reference

### Backend (.env)

| Variable | Description | Example |
|----------|-------------|---------|
| GEMINI_API_KEY | Your Google Gemini API key | AIzaSy... |
| SECRET_KEY | Flask secret key | random-secret-string |
| PORT | Backend port number | 5000 |

## Getting Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the API key
5. Add it to your `.env` file

## Next Steps

- Upload a test resume to see the analysis
- Customize the Gemini prompts in `backend/app/services/gemini_service.py`
- Modify the UI components in `frontend/src/components/`
- Add database integration for persistent storage
- Implement user authentication

## Support

For issues or questions:
- Check the [README.md](README.md)
- Review the code comments
- Check API endpoint documentation

## Development Tips

1. Keep backend and frontend terminals open simultaneously
2. Backend auto-reloads on code changes (debug mode)
3. Frontend auto-reloads on save
4. Use browser DevTools to debug frontend issues
5. Check terminal logs for backend errors

Happy coding! 🚀