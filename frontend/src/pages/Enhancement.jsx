import React, { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { enhancementAPI } from '../services/api';

const Enhancement = () => {
  const { id } = useParams();
  const [enhancements, setEnhancements] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    const generateEnhancements = async () => {
      try {
        setLoading(true);
        const response = await enhancementAPI.generate(id);
        setEnhancements(response.data.enhancements);
      } catch (err) {
        setError(err.response?.data?.error || 'Enhancement generation failed');
      } finally {
        setLoading(false);
      }
    };

    generateEnhancements();
  }, [id]);

  if (loading) {
    return (
      <div className="container mx-auto px-4 py-12 text-center">
        <div className="text-2xl">Generating enhancement suggestions...</div>
        <div className="mt-4 text-gray-600">This may take a few seconds</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="container mx-auto px-4 py-12 text-center">
        <div className="text-2xl text-red-600">{error}</div>
      </div>
    );
  }

  return (
    <div className="container mx-auto px-4 py-12">
      <div className="max-w-6xl mx-auto">
        <h1 className="text-4xl font-bold text-gray-800 mb-8">Enhancement Suggestions</h1>

        {/* Overall Strategy */}
        {enhancements.overall_strategy && (
          <div className="bg-blue-50 border-l-4 border-blue-600 p-6 mb-8">
            <h2 className="text-xl font-bold text-blue-800 mb-2">Overall Strategy</h2>
            <p className="text-gray-700">{enhancements.overall_strategy}</p>
          </div>
        )}

        {/* Specific Enhancements */}
        {enhancements.enhancements && enhancements.enhancements.length > 0 && (
          <div className="mb-8">
            <h2 className="text-2xl font-bold text-gray-800 mb-4">Specific Improvements</h2>
            <div className="space-y-6">
              {enhancements.enhancements.map((enhancement, index) => (
                <div key={index} className="bg-white rounded-lg shadow-lg p-6">
                  <div className="flex items-center justify-between mb-3">
                    <h3 className="text-lg font-bold text-gray-800">
                      {enhancement.section}
                    </h3>
                    <span
                      className={`px-3 py-1 rounded-full text-sm font-semibold ${
                        enhancement.impact === 'high'
                          ? 'bg-red-100 text-red-700'
                          : enhancement.impact === 'medium'
                          ? 'bg-yellow-100 text-yellow-700'
                          : 'bg-green-100 text-green-700'
                      }`}
                    >
                      {enhancement.impact} impact
                    </span>
                  </div>
                  
                  <div className="mb-3">
                    <div className="text-sm text-gray-500 mb-1">Original:</div>
                    <div className="bg-gray-50 p-3 rounded border-l-4 border-gray-300">
                      {enhancement.original}
                    </div>
                  </div>
                  
                  <div className="mb-3">
                    <div className="text-sm text-gray-500 mb-1">Enhanced:</div>
                    <div className="bg-green-50 p-3 rounded border-l-4 border-green-500">
                      {enhancement.enhanced}
                    </div>
                  </div>
                  
                  <div className="text-sm text-gray-600">
                    <strong>Why:</strong> {enhancement.reason}
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Action Verbs */}
        {enhancements.action_verbs && enhancements.action_verbs.length > 0 && (
          <div className="bg-white rounded-lg shadow-lg p-6 mb-8">
            <h2 className="text-xl font-bold text-gray-800 mb-4">Powerful Action Verbs to Use</h2>
            <div className="flex flex-wrap gap-2">
              {enhancements.action_verbs.map((verb, index) => (
                <span
                  key={index}
                  className="bg-blue-100 text-blue-700 px-3 py-1 rounded-full text-sm font-semibold"
                >
                  {verb}
                </span>
              ))}
            </div>
          </div>
        )}

        {/* Keywords */}
        {enhancements.keywords && enhancements.keywords.length > 0 && (
          <div className="bg-white rounded-lg shadow-lg p-6 mb-8">
            <h2 className="text-xl font-bold text-gray-800 mb-4">Keywords to Include</h2>
            <div className="flex flex-wrap gap-2">
              {enhancements.keywords.map((keyword, index) => (
                <span
                  key={index}
                  className="bg-purple-100 text-purple-700 px-3 py-1 rounded-full text-sm font-semibold"
                >
                  {keyword}
                </span>
              ))}
            </div>
          </div>
        )}

        {/* Navigation */}
        <div className="flex gap-4 justify-center">
          <Link
            to="/upload"
            className="bg-gray-600 text-white px-8 py-3 rounded-lg font-semibold hover:bg-gray-700 transition"
          >
            Upload Another Resume
          </Link>
          <Link
            to="/history"
            className="bg-blue-600 text-white px-8 py-3 rounded-lg font-semibold hover:bg-blue-700 transition"
          >
            View History
          </Link>
        </div>
      </div>
    </div>
  );
};

export default Enhancement;