try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False

from config import Config
import json

class GeminiService:
    def __init__(self):
        if GEMINI_AVAILABLE and Config.GEMINI_API_KEY and Config.GEMINI_API_KEY != 'your_gemini_api_key_here':
            genai.configure(api_key=Config.GEMINI_API_KEY)
            self.model = genai.GenerativeModel('gemini-pro')
            self.use_mock = False
        else:
            self.use_mock = True
            print("⚠️  Using MOCK Gemini Service - Install Python 3.9+ and google-generativeai for real AI features")
    
    def analyze_resume(self, resume_text):
        """Analyze resume and provide detailed scoring and feedback"""
        
        if self.use_mock:
            # Return mock data for testing
            return self._get_mock_analysis(resume_text)
        
        prompt = f"""
Analyze this resume and provide a comprehensive assessment. Return your response as a valid JSON object with the following structure:

{{
  "ats_score": <number 0-100>,
  "score_breakdown": {{
    "format_structure": <number 0-25>,
    "content_quality": <number 0-25>,
    "keyword_optimization": <number 0-25>,
    "completeness": <number 0-25>
  }},
  "strengths": [<list of 3-5 specific strengths>],
  "weaknesses": [<list of 3-5 specific weaknesses>],
  "missing_elements": [<list of missing standard sections or information>],
  "formatting_issues": [<list of formatting problems>],
  "recommendations": [<list of 5-7 actionable recommendations>]
}}

Resume Content:
{resume_text}

Provide specific, actionable insights based on industry best practices and ATS optimization.
"""
        try:
            response = self.model.generate_content(prompt)
            # Parse JSON from response
            result_text = response.text
            # Clean up markdown code blocks if present
            if result_text.startswith('```json'):
                result_text = result_text[7:]
            if result_text.startswith('```'):
                result_text = result_text[3:]
            if result_text.endswith('```'):
                result_text = result_text[:-3]
            
            result = json.loads(result_text.strip())
            return result
        except json.JSONDecodeError as e:
            # Fallback if JSON parsing fails
            return self._get_mock_analysis(resume_text)
        except Exception as e:
            raise Exception(f"Error analyzing resume: {str(e)}")
    
    def _get_mock_analysis(self, resume_text):
        """Return mock analysis data for testing"""
        word_count = len(resume_text.split())
        has_email = '@' in resume_text
        has_phone = any(char.isdigit() for char in resume_text)
        
        base_score = 65
        if word_count > 200:
            base_score += 10
        if has_email:
            base_score += 5
        if has_phone:
            base_score += 5
        
        return {
            "ats_score": min(base_score, 95),
            "score_breakdown": {
                "format_structure": 18,
                "content_quality": 19,
                "keyword_optimization": 16,
                "completeness": 17
            },
            "strengths": [
                "Resume successfully uploaded and parsed",
                f"Document contains {word_count} words showing detailed content",
                "Contact information appears to be present" if has_email or has_phone else "Clear structure detected"
            ],
            "weaknesses": [
                "⚠️ MOCK DATA: Upgrade to Python 3.9+ for real AI analysis",
                "Install google-generativeai library for actual insights",
                "Add Gemini API key to get personalized recommendations"
            ],
            "missing_elements": [
                "Real AI analysis (requires Python 3.9+)"
            ],
            "formatting_issues": [
                "Using placeholder analysis - see PYTHON_VERSION_NOTE.txt"
            ],
            "recommendations": [
                "Upgrade Python to 3.9 or higher",
                "Install google-generativeai package",
                "Add your Gemini API key to backend/.env",
                "Restart the server to enable real AI features",
                "For now, you can test the upload and UI functionality"
            ]
        }
    
    def generate_enhancements(self, resume_text):
        """Generate specific enhancement suggestions for the resume"""
        
        if self.use_mock:
            return self._get_mock_enhancements(resume_text)
        
        prompt = f"""
Provide specific enhancement suggestions for this resume. Return your response as a valid JSON object:

{{
  "enhancements": [
    {{
      "section": "<section name>",
      "original": "<original text>",
      "enhanced": "<improved version>",
      "reason": "<why this change improves the resume>",
      "impact": "<low/medium/high>"
    }}
  ],
  "action_verbs": [<list of powerful action verbs to use>],
  "keywords": [<list of industry keywords to add>],
  "overall_strategy": "<brief strategy for improvement>"
}}

Resume Content:
{resume_text}

Focus on concrete, specific improvements that will increase ATS scores and appeal to recruiters.
"""
        try:
            response = self.model.generate_content(prompt)
            result_text = response.text
            # Clean up markdown code blocks if present
            if result_text.startswith('```json'):
                result_text = result_text[7:]
            if result_text.startswith('```'):
                result_text = result_text[3:]
            if result_text.endswith('```'):
                result_text = result_text[:-3]
            
            result = json.loads(result_text.strip())
            return result
        except json.JSONDecodeError:
            return self._get_mock_enhancements(resume_text)
        except Exception as e:
            raise Exception(f"Error generating enhancements: {str(e)}")
    
    def _get_mock_enhancements(self, resume_text):
        """Return mock enhancement data for testing"""
        return {
            "enhancements": [
                {
                    "section": "System Notice",
                    "original": "Using basic analysis",
                    "enhanced": "Will use AI-powered analysis after Python upgrade",
                    "reason": "Requires Python 3.9+ and Google Generative AI library",
                    "impact": "high"
                }
            ],
            "action_verbs": [
                "Achieved", "Implemented", "Developed", "Led", "Optimized",
                "Streamlined", "Collaborated", "Spearheaded", "Executed", "Delivered"
            ],
            "keywords": [
                "Leadership", "Team Collaboration", "Project Management",
                "Problem Solving", "Data Analysis", "Communication"
            ],
            "overall_strategy": "⚠️ MOCK DATA: Upgrade to Python 3.9+ and install google-generativeai for real AI-powered enhancement suggestions. See PYTHON_VERSION_NOTE.txt for details."
        }