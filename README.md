# Credit Card Default Prediction System

A complete machine learning application for predicting credit card default risk with multiple interfaces: REST API, Streamlit dashboard, and modern React frontend.

## Project Overview

This project uses the UCI Credit Card dataset to build an XGBoost classification model that predicts whether a customer will default on their credit card payment. The system includes:

- **Data Processing**: ETL pipeline for data cleaning and preparation
- **Machine Learning**: XGBoost model with SMOTE for handling class imbalance
- **REST API**: FastAPI backend for model serving
- **Web Dashboard**: Streamlit interactive dashboard
- **React Frontend**: Modern web interface for predictions

## Project Structure

```
credit card prediction/
├── data/
│   ├── raw/                          # Raw data files
│   │   └── UCI_Credit_Card.csv
│   └── processed/                    # Cleaned data
│       └── cleaned.csv
├── models/                           # Trained models
│   ├── xgb_model.joblib
│   └── scaler.joblib
├── reports/                          # Analysis reports
│   ├── default_dist.png
│   └── correlation.png
├── src/                              # Source code
│   ├── etl.py                        # Data processing
│   ├── eda.py                        # Exploratory data analysis
│   ├── train_model.py                # Model training
│   └── predict.py                    # Prediction utility
├── backend/                          # FastAPI backend
│   └── main.py
├── dashboard/                        # Streamlit dashboard
│   └── streamlit_app.py
├── frontend/                         # React frontend
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── README.md
├── requirement.txt                   # Python dependencies
└── README.md                         # This file
```

## Installation & Setup

### Prerequisites

- Python 3.8+
- Node.js 14+
- pip and npm

### Step 1: Install Python Dependencies

```bash
pip install -r requirement.txt
```

### Step 2: Data Processing

Run the ETL pipeline to clean and prepare the data:

```bash
python -m src.etl
```

This will:
- Load the raw UCI Credit Card dataset
- Clean the data (handle education categories, remove duplicates, drop NaN values)
- Save processed data to `data/processed/cleaned.csv`

### Step 3: Exploratory Data Analysis

Generate analysis reports:

```bash
python -m src.eda
```

This creates visualizations in the `reports/` directory:
- `default_dist.png`: Distribution of default cases
- `correlation.png`: Correlation matrix heatmap

### Step 4: Train the Model

Train the XGBoost model:

```bash
python -m src.train_model
```

This will:
- Load the cleaned data
- Split into train/test sets (80/20)
- Apply StandardScaler normalization
- Handle class imbalance with SMOTE
- Train XGBoost classifier
- Save model and scaler to `models/` directory
- Print classification metrics and ROC AUC score

### Step 5: Run the Backend API

Start the FastAPI server:

```bash
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

API Documentation: `http://localhost:8000/docs`

### Step 6: Run the Streamlit Dashboard (Optional)

In a new terminal:

```bash
streamlit run dashboard/streamlit_app.py
```

Opens at `http://localhost:8501`

### Step 7: Run the React Frontend

In a new terminal, navigate to the frontend directory:

```bash
cd frontend
npm install
npm start
```

Opens at `http://localhost:3000`

## Usage

### Using the REST API

Send a POST request to `/predict` with customer data:

```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "LIMIT_BAL": 200000,
    "SEX": 1,
    "EDUCATION": 2,
    "MARRIAGE": 1,
    "AGE": 30,
    "PAY_0": 0,
    "PAY_2": 0,
    "PAY_3": 0,
    "PAY_4": 0,
    "PAY_5": 0,
    "PAY_6": 0,
    "BILL_AMT1": 5000,
    "BILL_AMT2": 4000,
    "BILL_AMT3": 3000,
    "BILL_AMT4": 2000,
    "BILL_AMT5": 1000,
    "BILL_AMT6": 0,
    "PAY_AMT1": 2000,
    "PAY_AMT2": 1500,
    "PAY_AMT3": 1000,
    "PAY_AMT4": 900,
    "PAY_AMT5": 800,
    "PAY_AMT6": 700
  }'
```

Response:
```json
{
  "prediction": 0,
  "probability": 0.15
}
```

### Using Python Script

```python
from src.predict import predict_sample

sample = {
    "LIMIT_BAL": 200000,
    "SEX": 1,
    "EDUCATION": 2,
    "MARRIAGE": 1,
    "AGE": 30,
    "PAY_0": 0,
    "PAY_2": 0,
    "PAY_3": 0,
    "PAY_4": 0,
    "PAY_5": 0,
    "PAY_6": 0,
    "BILL_AMT1": 5000,
    "BILL_AMT2": 4000,
    "BILL_AMT3": 3000,
    "BILL_AMT4": 2000,
    "BILL_AMT5": 1000,
    "BILL_AMT6": 0,
    "PAY_AMT1": 2000,
    "PAY_AMT2": 1500,
    "PAY_AMT3": 1000,
    "PAY_AMT4": 900,
    "PAY_AMT5": 800,
    "PAY_AMT6": 700
}

result = predict_sample(sample)
print(result)
```

## Features

### Input Features

- **LIMIT_BAL**: Credit limit (NT$)
- **SEX**: Gender (1=male, 2=female)
- **EDUCATION**: Education level (1=graduate, 2=university, 3=high school, 4=others)
- **MARRIAGE**: Marital status (1=married, 2=single, 3=divorced)
- **AGE**: Age (years)
- **PAY_0, PAY_2-PAY_6**: Repayment status (months 1, 2, 3, 4, 5, 6)
- **BILL_AMT1-BILL_AMT6**: Bill statement amount (NT$)
- **PAY_AMT1-PAY_AMT6**: Previous payment amount (NT$)

### Output

- **prediction**: 0 (No Default) or 1 (Default)
- **probability**: Probability of default (0-1)

## Model Details

- **Algorithm**: XGBoost Classifier
- **Training Data**: 24,000 samples (80%)
- **Test Data**: 6,000 samples (20%)
- **Class Balancing**: SMOTE (Synthetic Minority Over-sampling Technique)
- **Feature Scaling**: StandardScaler
- **Evaluation Metrics**: Classification Report, ROC AUC Score, Confusion Matrix

## Technologies Used

### Backend
- Python 3.8+
- pandas: Data manipulation
- scikit-learn: Machine learning utilities
- XGBoost: Gradient boosting classifier
- imbalanced-learn: SMOTE for class balancing
- FastAPI: REST API framework
- Streamlit: Interactive dashboard
- joblib: Model serialization

### Frontend
- React 18: UI framework
- Axios: HTTP client
- CSS3: Styling
- Lucide React: Icons

## API Endpoints

### POST /predict
Predict credit card default risk for a customer

**Request Body:**
```json
{
  "LIMIT_BAL": float,
  "SEX": int,
  "EDUCATION": int,
  "MARRIAGE": int,
  "AGE": int,
  "PAY_0": int,
  "PAY_2": int,
  "PAY_3": int,
  "PAY_4": int,
  "PAY_5": int,
  "PAY_6": int,
  "BILL_AMT1": float,
  "BILL_AMT2": float,
  "BILL_AMT3": float,
  "BILL_AMT4": float,
  "BILL_AMT5": float,
  "BILL_AMT6": float,
  "PAY_AMT1": float,
  "PAY_AMT2": float,
  "PAY_AMT3": float,
  "PAY_AMT4": float,
  "PAY_AMT5": float,
  "PAY_AMT6": float
}
```

**Response:**
```json
{
  "prediction": int,
  "probability": float
}
```

## Troubleshooting

### Model Files Not Found
Ensure you've run `python -m src.train_model` to generate the model files.

### Backend Connection Error
Make sure the FastAPI server is running on `http://localhost:8000`

### Data File Not Found
Verify that `UCI_Credit_Card.csv` exists in `data/raw/` directory

### CORS Issues
The backend is configured to accept requests from `http://localhost:3000`

## Performance Metrics

The model achieves:
- High precision and recall on both classes
- Strong ROC AUC score indicating good discrimination ability
- Balanced performance after SMOTE application

## Future Improvements

- Hyperparameter tuning with GridSearchCV
- Feature engineering and selection
- Cross-validation for robust evaluation
- Model interpretability (SHAP values)
- Deployment to cloud platforms
- Advanced data visualization
- User authentication and logging

## License

MIT License

## Contact

For questions or issues, please refer to the project documentation or create an issue in the repository.
"# creditcardprediction" 
