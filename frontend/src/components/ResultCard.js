import React from 'react';
import './ResultCard.css';

function ResultCard({ result }) {
  const { prediction, probability } = result;
  const isDefault = prediction === 1;
  const percentageProbability = (probability * 100).toFixed(2);

  return (
    <div className={`result-card ${isDefault ? 'default' : 'no-default'}`}>
      <div className="result-icon">
        {isDefault ? '⚠️' : '✅'}
      </div>
      
      <h2 className="result-title">
        {isDefault ? 'High Default Risk' : 'Low Default Risk'}
      </h2>

      <div className="probability-section">
        <p className="probability-label">Default Probability</p>
        <div className="probability-bar">
          <div 
            className="probability-fill" 
            style={{ width: `${percentageProbability}%` }}
          ></div>
        </div>
        <p className="probability-value">{percentageProbability}%</p>
      </div>

      <div className="result-details">
        <div className="detail-item">
          <span className="detail-label">Prediction</span>
          <span className={`detail-value ${isDefault ? 'default' : 'no-default'}`}>
            {isDefault ? 'Default' : 'No Default'}
          </span>
        </div>
        <div className="detail-item">
          <span className="detail-label">Confidence</span>
          <span className="detail-value">
            {Math.max(probability, 1 - probability) * 100}%
          </span>
        </div>
      </div>

      <div className={`result-message ${isDefault ? 'warning' : 'success'}`}>
        {isDefault 
          ? 'This customer has a high likelihood of defaulting on their credit card payment.'
          : 'This customer has a low likelihood of defaulting on their credit card payment.'
        }
      </div>
    </div>
  );
}

export default ResultCard;
