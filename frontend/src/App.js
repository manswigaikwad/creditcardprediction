import React, { useState } from 'react';
import axios from 'axios';
import PredictionForm from './components/PredictionForm';
import ResultCard from './components/ResultCard';
import './App.css';

function App() {
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handlePredict = async (formData) => {
    setLoading(true);
    setError(null);
    try {
      const response = await axios.post('http://localhost:8000/predict', formData);
      setResult(response.data);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to get prediction. Make sure the backend is running on http://localhost:8000');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      <div className="app-header">
        <h1>💳 Credit Card Default Prediction</h1>
        <p>Predict the likelihood of credit card default using machine learning</p>
      </div>

      <div className="app-content">
        <div className="form-section">
          <PredictionForm onSubmit={handlePredict} loading={loading} />
        </div>

        <div className="result-section">
          {error && (
            <div className="error-message">
              <p>⚠️ {error}</p>
            </div>
          )}
          {result && <ResultCard result={result} />}
          {!result && !error && (
            <div className="placeholder">
              <p>Fill in the form and click "Predict" to see results</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default App;
