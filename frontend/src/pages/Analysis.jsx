import React, { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { analysisAPI } from '../services/api';
import ScoreCard from '../components/ScoreCard';

const Analysis = () => {
  const { id } = useParams();
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    const runAnalysis = async () => {
      try {
        setLoading(true);
        const response = await analysisAPI.analyze(id);
        setAnalysis(response.data.analysis);
      } catch (err) {
        setError(err.response?.data?.error || 'Analysis failed');
      } finally {
        setLoading(false);
      }
    };

    runAnalysis();
  }, [id]);

  if (loading) {
    return (
      <div className="container mx-auto px-4 py-12 text-center">
        <div className="text-2xl">Analyzing your resume...</div>
        <div className="mt-4 text-gray-600">This may take a few seconds</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="container mx-auto px-4 py-12 text-center">
        <div className="text-2xl text-red-600">{error}</div>
        <Link to="/upload" className="mt-4 inline-block text-blue-600 hover:underline">
          Upload another resume
        </Link>
      </div>
    );
  }

  return (
    <div className="container mx-auto px-4 py-12">
      <div className="max-w-6xl mx-auto">
        <h1 className="text-4xl font-bold text-gray-800 mb-8">Resume Analysis</h1>

        {/* Overall Score */}
        <div className="bg-white rounded-lg shadow-lg p-8 mb-8">
          <div className="text-center mb-6">
            <div className="text-6xl font-bold text-blue-600 mb-2">
              {analysis.ats_score}
            </div>
            <div className="text-xl text-gray-600">ATS Score</div>
          </div>

          {/* Score Breakdown */}
          <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-4">
            <ScoreCard
              score={analysis.score_breakdown.format_structure}
              label="Format & Structure"
            />
            <ScoreCard
              score={analysis.score_breakdown.content_quality}
              label="Content Quality"
            />
            <ScoreCard
              score={analysis.score_breakdown.keyword_optimization}
              label="Keyword Optimization"
            />
            <ScoreCard
              score={analysis.score_breakdown.completeness}
              label="Completeness"
            />
          </div>
        </div>

        {/* Strengths */}
        <div className="bg-white rounded-lg shadow-lg p-8 mb-8">
          <h2 className="text-2xl font-bold text-green-600 mb-4">✓ Strengths</h2>
          <ul className="space-y-2">
            {analysis.strengths.map((strength, index) => (
              <li key={index} className="flex items-start">
                <span className="text-green-500 mr-2">•</span>
                <span>{strength}</span>
              </li>
            ))}
          </ul>
        </div>

        {/* Weaknesses */}
        <div className="bg-white rounded-lg shadow-lg p-8 mb-8">
          <h2 className="text-2xl font-bold text-red-600 mb-4">⚠ Areas for Improvement</h2>
          <ul className="space-y-2">
            {analysis.weaknesses.map((weakness, index) => (
              <li key={index} className="flex items-start">
                <span className="text-red-500 mr-2">•</span>
                <span>{weakness}</span>
              </li>
            ))}
          </ul>
        </div>

        {/* Recommendations */}
        <div className="bg-white rounded-lg shadow-lg p-8 mb-8">
          <h2 className="text-2xl font-bold text-blue-600 mb-4">💡 Recommendations</h2>
          <ul className="space-y-2">
            {analysis.recommendations.map((rec, index) => (
              <li key={index} className="flex items-start">
                <span className="text-blue-500 mr-2">•</span>
                <span>{rec}</span>
              </li>
            ))}
          </ul>
        </div>

        {/* Action Button */}
        <div className="text-center">
          <Link
            to={`/enhancement/${id}`}
            className="inline-block bg-blue-600 text-white px-8 py-4 rounded-lg text-lg font-semibold hover:bg-blue-700 transition"
          >
            Get Enhancement Suggestions
          </Link>
        </div>
      </div>
    </div>
  );
};

export default Analysis;