# Credit Card Default Prediction Frontend

A modern React-based web application for predicting credit card default risk using machine learning.

## Features

- **Interactive Form**: User-friendly interface to input customer financial data
- **Real-time Predictions**: Get instant predictions from the ML model
- **Visual Results**: Clear visualization of default probability and risk assessment
- **Responsive Design**: Works seamlessly on desktop and mobile devices
- **Modern UI**: Built with React and styled with CSS3

## Prerequisites

- Node.js (v14 or higher)
- npm or yarn
- Backend API running on `http://localhost:8000`

## Installation

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

## Running the Application

Start the development server:
```bash
npm start
```

The application will open at `http://localhost:3000`

## Building for Production

Create an optimized production build:
```bash
npm build
```

## API Integration

The frontend communicates with the FastAPI backend at `http://localhost:8000/predict`

Make sure the backend is running before using the application.

## Project Structure

```
frontend/
├── public/
│   └── index.html
├── src/
│   ├── components/
│   │   ├── PredictionForm.js
│   │   ├── PredictionForm.css
│   │   ├── ResultCard.js
│   │   └── ResultCard.css
│   ├── App.js
│   ├── App.css
│   └── index.js
├── package.json
└── README.md
```

## Technologies Used

- React 18
- Axios for API calls
- CSS3 for styling
- Lucide React for icons

## License

MIT
