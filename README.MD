# Titanic Survival Prediction System

## Project Overview
This project is a **machine learning system** that predicts whether a passenger survived the Titanic disaster based on selected features.  
The system uses the **Titanic dataset** and implements a **Logistic Regression classifier** trained on features such as:

- Passenger Class (`Pclass`)  
- Sex (`Sex`)  
- Age (`Age`)  
- Fare (`Fare`)  
- Port of Embarkation (`Embarked`)  

The trained model is then deployed as a **web application** using Flask, allowing users to input passenger details and get a survival prediction.

---

## Project Structure

TitanicSurvivalPrediction_project/
│
├── app.py # Flask web application
├── requirements.txt # Python dependencies
├── Procfile # Deployment file for Render
├── model/
│ ├── titanic_survival_model.pkl # Saved Logistic Regression model
│ └── scaler.pkl # Feature scaler
├── templates/
│ └── index.html # HTML interface for web app
└── static/
└── style.css # CSS styling

---

## Features Used
The model uses **five input features**:

1. `Pclass` – Passenger class (1, 2, 3)  
2. `Sex` – Male/Female  
3. `Age` – Age of passenger  
4. `Fare` – Ticket fare  
5. `Embarked` – Port of embarkation (C = Cherbourg, Q = Queenstown, S = Southampton)  

**Target variable:** `Survived` (1 = Survived, 0 = Did Not Survive)

---

## How to Run Locally

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/Titanic_Project_yourName_matricNo.git
cd Titanic_Project_yourName_matricNo
Install dependencies


pip install -r requirements.txt
Run Flask application


python app.py
Open in browser


http://127.0.0.1:5000
```

## How to Use the Web App
1. **Enter passenger details in the form:**

- Passenger Class

- Sex

- Age

- Fare

- Embarked

2. **Click Predict**

- The app will display:
 ```
Survived ✅ or Did Not Survive ❌
```

## Model Details
- Algorithm: Logistic Regression

- Preprocessing:

- Missing value imputation (median for Age/Fare, mode for Embarked)

- Categorical encoding (Sex → 0/1, Embarked → 0/1/2)

- Feature scaling (StandardScaler)

- Persistence: Model and scaler saved using Joblib

## Deployment
The app is deployed on Render.com:

Live URL: https://titanicsurvivalpredictions-olubunmi.onrender.com/

## Author
**Name:** Olubunmi Damilola

**Matric Number:** 23CG034129

## Acknowledgments
**Titanic dataset:** Kaggle – Titanic: Machine Learning from Disaster

**Flask documentation:** https://flask.palletsprojects.com/
