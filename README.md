# Trustworthy AI-Based Smart Travel Planner and Itinerary Recommendation System

## Project Overview

The **Trustworthy AI-Based Smart Travel Planner and Itinerary Recommendation System** is an AI-based web application that helps users plan their trips according to their budget, travel duration, number of travellers, interests, and travel month.

The system recommends suitable tourist destinations and helps users create personalized travel itineraries. It also focuses on trustworthy AI by providing explainability, fairness evaluation, trust validation, and robustness testing.

## Objectives

- Recommend suitable travel destinations based on user preferences.
- Help users plan trips within their available budget.
- Generate personalized travel itineraries.
- Estimate travel expenses.
- Explain AI recommendations using SHAP.
- Evaluate fairness and reliability of the recommendation system.
- Test the robustness of the system under different input conditions.

## Key Features

- **Destination Recommendation:** Suggests destinations based on budget, interests, duration, number of travellers, and month.
- **Budget-Based Planning:** Helps users select destinations according to their budget.
- **Itinerary Generation:** Creates a travel plan based on the selected destination and duration.
- **Expense Estimation:** Provides estimated travel expenses.
- **AI Explainability:** Uses SHAP to understand the factors influencing model predictions.
- **Trust Validation:** Evaluates the reliability and logical consistency of recommendations.
- **Fairness Evaluation:** Examines whether recommendations show unfair differences across destination groups.
- **Robustness Testing:** Checks how the system responds to changes in user inputs.
- **User Authentication:** Provides registration and login functionality.

## Technologies Used

### Frontend
- React.js
- Vite
- HTML
- CSS
- JavaScript

### Backend
- Python
- FastAPI
- SQLite

### Machine Learning and AI
- Pandas
- NumPy
- Scikit-learn
- SHAP
- Matplotlib

### Development Tools
- Visual Studio Code
- Jupyter Notebook
- Git and GitHub

## Project Structure

Trustworthy-AI-Travel-Planner/
│
├── backend/
│   ├── main.py
│   ├── auth.py
│   ├── schemas.py
│   ├── database.py          # Only if this file exists / is implemented
│   └── requirements.txt
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── MapView.jsx
│   │   ├── Login.jsx
│   │   └── Register.jsx
│   ├── package.json
│   ├── package-lock.json
│   └── index.html
│
├── data/
│   ├── raw/
│   └── processed/
│       ├── destination_features.csv
│       ├── fairness_reports/
│       └── trust_reports/
│
├── models/
│   ├── recommendation_model.pkl  # Only if you have this model
│   └── model_card.json           # Add when prepared
│
├── notebooks/
│
├── src/
│   ├── recommendation_engine.py
│   ├── explainability.py
│   ├── trust_validation.py
│   └── robustness_testing.py
│
├── tests/
│   ├── test_recommendation.py
│   ├── test_explainability.py
│   ├── test_trust_validation.py
│   └── test_robustness.py
│
├── README.md
├── LICENSE
└── .gitignore

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/shantighosh/Trustworthy-AI-Travel-Planner.git
```

### 2. Open the Project Folder

```bash
cd Trustworthy-AI-Travel-Planner
```

### 3. Install Backend Dependencies

```bash
pip install -r backend/requirements.txt
```

### 4. Run the Backend

From the project root directory:

```bash
python -m uvicorn backend.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

API Documentation:

```text
http://127.0.0.1:8000/docs
```

### 5. Install Frontend Dependencies

Open another terminal:

```bash
cd frontend
npm install
```

### 6. Run the Frontend

```bash
npm run dev
```

Open the local URL displayed in the terminal, usually:

```text
http://localhost:5173
```

## Trustworthy AI Components

### 1. Explainable AI

SHAP (SHapley Additive exPlanations) is used to understand how different input features influence model predictions and recommendation scores.

### 2. Trust Validation

The system evaluates recommendation quality through validation checks, including logical consistency and recommendation reliability.

### 3. Fairness Evaluation

Fairness testing examines whether the recommendation system behaves consistently across different groups of destinations.

### 4. Robustness Testing

Robustness testing checks whether small changes in input values cause unexpected changes in system recommendations.

## Future Enhancements

- Integration with real-time weather APIs.
- Integration with maps and distance APIs.
- Hotel and transportation booking integration.
- Real-time travel cost updates.
- More advanced personalized recommendation models.
- Deployment as a live web application.

## Author

**Shanti Ghosh**

B.Tech in Computer Science and Engineering – Data Science

Brainware University

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
