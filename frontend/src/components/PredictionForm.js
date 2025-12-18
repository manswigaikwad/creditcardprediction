import React, { useState } from 'react';
import './PredictionForm.css';

function PredictionForm({ onSubmit, loading }) {
  const [formData, setFormData] = useState({
    LIMIT_BAL: 200000,
    SEX: 1,
    EDUCATION: 2,
    MARRIAGE: 1,
    AGE: 30,
    PAY_0: 0,
    PAY_2: 0,
    PAY_3: 0,
    PAY_4: 0,
    PAY_5: 0,
    PAY_6: 0,
    BILL_AMT1: 5000,
    BILL_AMT2: 4000,
    BILL_AMT3: 3000,
    BILL_AMT4: 2000,
    BILL_AMT5: 1000,
    BILL_AMT6: 0,
    PAY_AMT1: 2000,
    PAY_AMT2: 1500,
    PAY_AMT3: 1000,
    PAY_AMT4: 900,
    PAY_AMT5: 800,
    PAY_AMT6: 700,
  });

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: isNaN(value) ? value : parseFloat(value)
    }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    onSubmit(formData);
  };

  return (
    <form onSubmit={handleSubmit} className="prediction-form">
      <h2>Customer Information</h2>

      <div className="form-group">
        <label>Credit Limit (LIMIT_BAL)</label>
        <input
          type="number"
          name="LIMIT_BAL"
          value={formData.LIMIT_BAL}
          onChange={handleChange}
          disabled={loading}
        />
      </div>

      <div className="form-row">
        <div className="form-group">
          <label>Age</label>
          <input
            type="number"
            name="AGE"
            value={formData.AGE}
            onChange={handleChange}
            disabled={loading}
          />
        </div>
        <div className="form-group">
          <label>Sex</label>
          <select name="SEX" value={formData.SEX} onChange={handleChange} disabled={loading}>
            <option value={1}>Male</option>
            <option value={2}>Female</option>
          </select>
        </div>
      </div>

      <div className="form-row">
        <div className="form-group">
          <label>Education</label>
          <select name="EDUCATION" value={formData.EDUCATION} onChange={handleChange} disabled={loading}>
            <option value={1}>Graduate School</option>
            <option value={2}>University</option>
            <option value={3}>High School</option>
            <option value={4}>Others</option>
          </select>
        </div>
        <div className="form-group">
          <label>Marriage</label>
          <select name="MARRIAGE" value={formData.MARRIAGE} onChange={handleChange} disabled={loading}>
            <option value={1}>Married</option>
            <option value={2}>Single</option>
            <option value={3}>Divorced</option>
          </select>
        </div>
      </div>

      <h3>Payment Status (Last 6 Months)</h3>
      <div className="form-row">
        <div className="form-group">
          <label>PAY_0</label>
          <input type="number" name="PAY_0" value={formData.PAY_0} onChange={handleChange} disabled={loading} />
        </div>
        <div className="form-group">
          <label>PAY_2</label>
          <input type="number" name="PAY_2" value={formData.PAY_2} onChange={handleChange} disabled={loading} />
        </div>
        <div className="form-group">
          <label>PAY_3</label>
          <input type="number" name="PAY_3" value={formData.PAY_3} onChange={handleChange} disabled={loading} />
        </div>
      </div>

      <div className="form-row">
        <div className="form-group">
          <label>PAY_4</label>
          <input type="number" name="PAY_4" value={formData.PAY_4} onChange={handleChange} disabled={loading} />
        </div>
        <div className="form-group">
          <label>PAY_5</label>
          <input type="number" name="PAY_5" value={formData.PAY_5} onChange={handleChange} disabled={loading} />
        </div>
        <div className="form-group">
          <label>PAY_6</label>
          <input type="number" name="PAY_6" value={formData.PAY_6} onChange={handleChange} disabled={loading} />
        </div>
      </div>

      <h3>Bill Amounts (Last 6 Months)</h3>
      <div className="form-row">
        <div className="form-group">
          <label>BILL_AMT1</label>
          <input type="number" name="BILL_AMT1" value={formData.BILL_AMT1} onChange={handleChange} disabled={loading} />
        </div>
        <div className="form-group">
          <label>BILL_AMT2</label>
          <input type="number" name="BILL_AMT2" value={formData.BILL_AMT2} onChange={handleChange} disabled={loading} />
        </div>
        <div className="form-group">
          <label>BILL_AMT3</label>
          <input type="number" name="BILL_AMT3" value={formData.BILL_AMT3} onChange={handleChange} disabled={loading} />
        </div>
      </div>

      <div className="form-row">
        <div className="form-group">
          <label>BILL_AMT4</label>
          <input type="number" name="BILL_AMT4" value={formData.BILL_AMT4} onChange={handleChange} disabled={loading} />
        </div>
        <div className="form-group">
          <label>BILL_AMT5</label>
          <input type="number" name="BILL_AMT5" value={formData.BILL_AMT5} onChange={handleChange} disabled={loading} />
        </div>
        <div className="form-group">
          <label>BILL_AMT6</label>
          <input type="number" name="BILL_AMT6" value={formData.BILL_AMT6} onChange={handleChange} disabled={loading} />
        </div>
      </div>

      <h3>Payment Amounts (Last 6 Months)</h3>
      <div className="form-row">
        <div className="form-group">
          <label>PAY_AMT1</label>
          <input type="number" name="PAY_AMT1" value={formData.PAY_AMT1} onChange={handleChange} disabled={loading} />
        </div>
        <div className="form-group">
          <label>PAY_AMT2</label>
          <input type="number" name="PAY_AMT2" value={formData.PAY_AMT2} onChange={handleChange} disabled={loading} />
        </div>
        <div className="form-group">
          <label>PAY_AMT3</label>
          <input type="number" name="PAY_AMT3" value={formData.PAY_AMT3} onChange={handleChange} disabled={loading} />
        </div>
      </div>

      <div className="form-row">
        <div className="form-group">
          <label>PAY_AMT4</label>
          <input type="number" name="PAY_AMT4" value={formData.PAY_AMT4} onChange={handleChange} disabled={loading} />
        </div>
        <div className="form-group">
          <label>PAY_AMT5</label>
          <input type="number" name="PAY_AMT5" value={formData.PAY_AMT5} onChange={handleChange} disabled={loading} />
        </div>
        <div className="form-group">
          <label>PAY_AMT6</label>
          <input type="number" name="PAY_AMT6" value={formData.PAY_AMT6} onChange={handleChange} disabled={loading} />
        </div>
      </div>

      <button type="submit" disabled={loading} className="submit-btn">
        {loading ? 'Predicting...' : 'Predict Default Risk'}
      </button>
    </form>
  );
}

export default PredictionForm;
