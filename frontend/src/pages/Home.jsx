import React from 'react';
import { Link } from 'react-router-dom';

const Home = () => {
  return (
    <div className="container mx-auto px-4 py-12">
      <div className="max-w-4xl mx-auto text-center">
        <h1 className="text-5xl font-bold text-gray-800 mb-6">
          Enhance Your Resume with AI
        </h1>
        <p className="text-xl text-gray-600 mb-12">
          Get instant feedback, ATS scores, and AI-powered suggestions to make your resume stand out
        </p>
        
        <Link
          to="/upload"
          className="inline-block bg-blue-600 text-white px-8 py-4 rounded-lg text-lg font-semibold hover:bg-blue-700 transition"
        >
          Upload Your Resume
        </Link>

        <div className="grid md:grid-cols-3 gap-8 mt-16">
          <div className="bg-white p-6 rounded-lg shadow-lg">
            <div className="text-4xl mb-4">📊</div>
            <h3 className="text-xl font-bold mb-2">ATS Score Analysis</h3>
            <p className="text-gray-600">
              Get a comprehensive score breakdown and see how well your resume performs with ATS systems
            </p>
          </div>
          
          <div className="bg-white p-6 rounded-lg shadow-lg">
            <div className="text-4xl mb-4">✨</div>
            <h3 className="text-xl font-bold mb-2">AI Enhancements</h3>
            <p className="text-gray-600">
              Receive specific suggestions to improve your resume content and formatting
            </p>
          </div>
          
          <div className="bg-white p-6 rounded-lg shadow-lg">
            <div className="text-4xl mb-4">📈</div>
            <h3 className="text-xl font-bold mb-2">Track Progress</h3>
            <p className="text-gray-600">
              View your enhancement history and track improvements over time
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Home;