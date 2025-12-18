# Running the Project in VS Code

This guide explains how to run all project components directly from VS Code.

## Quick Start

### Method 1: Using VS Code Tasks (Recommended)

1. **Open Command Palette**: `Ctrl + Shift + P`
2. **Type**: `Tasks: Run Task`
3. **Select** one of these tasks:
   - **ETL: Process Data** - Clean and prepare data
   - **Train: XGBoost Model** - Train the ML model
   - **EDA: Generate Reports** - Create analysis visualizations
   - **Predict: Test Model** - Test prediction functionality
   - **API: Start Backend Server** - Start FastAPI server (port 8000)
   - **Dashboard: Streamlit** - Start Streamlit dashboard (port 8501)
   - **Full Pipeline: ETL → Train → API** - Run complete pipeline

### Method 2: Using Run and Debug (F5)

1. **Open Run and Debug**: `Ctrl + Shift + D` or click the Run icon in sidebar
2. **Select Configuration** from dropdown:
   - Run ETL Pipeline
   - Train Model
   - Run EDA
   - Test Prediction
   - Start Backend API
3. **Click Green Play Button** or press `F5`

### Method 3: Using Terminal

Open integrated terminal (`Ctrl + ` `) and run:

```bash
# Data Processing
python -m src.etl

# Model Training
python -m src.train_model

# EDA Analysis
python -m src.eda

# Test Prediction
python -m src.predict

# Start Backend API
python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000

# Start Streamlit Dashboard
streamlit run dashboard/streamlit_app.py
```

## Running Complete Pipeline

### Option A: Sequential Execution
Run these in order in separate terminals:

**Terminal 1 - Data Processing:**
```bash
python -m src.etl
```

**Terminal 2 - Model Training:**
```bash
python -m src.train_model
```

**Terminal 3 - Backend API:**
```bash
python -m uvicorn backend.main:app --reload
```

### Option B: Using VS Code Task
1. `Ctrl + Shift + P` → `Tasks: Run Task`
2. Select `Full Pipeline: ETL → Train → API`

## Accessing the Running Application

### Backend API
- **URL**: `http://localhost:8000`
- **API Docs**: `http://localhost:8000/docs` (Interactive Swagger UI)
- **Test Endpoint**: POST `/predict`

### Streamlit Dashboard
- **URL**: `http://localhost:8501`
- **Features**: Interactive form with all input fields

### React Frontend
To run the React frontend:
```bash
cd frontend
npm install
npm start
```
- **URL**: `http://localhost:3000`

## VS Code Configuration Files

### `.vscode/launch.json`
Debug configurations for running Python modules. Use `F5` to launch.

### `.vscode/tasks.json`
Task definitions for running scripts. Use `Ctrl + Shift + P` → `Tasks: Run Task`

### `.vscode/settings.json`
Python interpreter and editor settings.

## Keyboard Shortcuts

| Action | Shortcut |
|--------|----------|
| Open Command Palette | `Ctrl + Shift + P` |
| Run Task | `Ctrl + Shift + P` → Type "Tasks: Run Task" |
| Open Run and Debug | `Ctrl + Shift + D` |
| Start Debugging | `F5` |
| Open Terminal | `Ctrl + ` ` |
| Stop Running Task | `Ctrl + C` in terminal |

## Troubleshooting

### "Python extension not installed"
- Install Python extension from VS Code marketplace
- Reload VS Code after installation

### "Module not found" error
- Ensure you're in the project root directory
- Check that `requirement.txt` packages are installed: `pip install -r requirement.txt`

### Port already in use
- Change port in the command: `--port 8001` instead of `8000`
- Or kill the process using the port

### Tasks not appearing
- Reload VS Code: `Ctrl + Shift + P` → `Developer: Reload Window`
- Check `.vscode/tasks.json` is in project root

## Project Structure for Reference

```
credit card prediction/
├── .vscode/
│   ├── launch.json      ← Debug configurations
│   ├── tasks.json       ← Task definitions
│   └── settings.json    ← Editor settings
├── src/
│   ├── etl.py           ← Data processing
│   ├── eda.py           ← Analysis
│   ├── train_model.py   ← Model training
│   └── predict.py       ← Prediction test
├── backend/
│   └── main.py          ← FastAPI server
├── dashboard/
│   └── streamlit_app.py ← Streamlit dashboard
├── frontend/            ← React app
├── data/
│   ├── raw/
│   └── processed/
├── models/
└── reports/
```

## Next Steps

1. **Process Data**: Run `ETL: Process Data` task
2. **Train Model**: Run `Train: XGBoost Model` task
3. **Start API**: Run `API: Start Backend Server` task
4. **Test Predictions**: Visit `http://localhost:8000/docs`
5. **Optional**: Run Streamlit or React frontend

## Tips

- **Run multiple tasks**: Open multiple terminals in VS Code
- **View output**: Each task opens in a new terminal panel
- **Stop tasks**: Click the trash icon or press `Ctrl + C` in terminal
- **Debug mode**: Use F5 to run with debugger enabled
- **Breakpoints**: Click line number to set breakpoints when debugging

---

For more details, see `README.md` and `SETUP_GUIDE.md`
