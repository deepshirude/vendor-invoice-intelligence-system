# 📦 Vendor Invoice Intelligence System

An end-to-end Machine Learning application that predicts freight costs and identifies high-risk vendor invoices using historical procurement data.

The project demonstrates the complete ML workflow, from SQL data extraction and feature engineering to model deployment through a Streamlit web application.

---

# 📌 Business Problem

Organizations process thousands of vendor invoices every month. Manual verification of freight charges and invoice discrepancies is time-consuming and prone to errors.

This project aims to:

- Predict freight costs before invoice approval.
- Detect potentially risky invoices requiring manual verification.
- Reduce manual effort in procurement operations.
- Support data-driven decision making.

---

# 🚀 Features

### 🚚 Freight Cost Prediction

- Predicts expected freight cost using a Linear Regression model.

Input:

- Quantity
- Invoice Amount
- Days to Invoice
- Days to Pay

Output:

- Predicted Freight Cost

---

### ⚠ Invoice Risk Detection

Classifies invoices as:

- 🟢 Normal
- 🔴 High Risk

Based on:

- Purchase Cost
- Invoice Cost
- Freight
- Receiving Delay

---

# 🧠 Machine Learning Pipeline

## Freight Prediction

- Data Cleaning
- Feature Engineering
- Linear Regression
- Model Evaluation
- Model Serialization using Joblib

Performance

- R² Score: **97%**

---

## Invoice Risk Detection

- SQL Join
- Feature Engineering
- Statistical Feature Selection (T-Test)
- StandardScaler
- Logistic Regression
- Decision Tree
- Random Forest
- GridSearchCV Hyperparameter Tuning

Performance

- F1 Score: **97.3%**
- Accuracy: **98.2%**

---

# 🛠 Tech Stack

- Python
- Pandas
- NumPy
- SQLite
- Scikit-Learn
- Streamlit
- Joblib

---

# 📂 Project Structure

```text
vendor_invoice_project/

├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   └── inventory.db
│
├── models/
│   ├── freight_model.pkl
│   ├── risk_model.pkl
│   ├── risk_model_tuned.pkl
│   └── scaler.pkl
│
├── src/
│   ├── data_loader.py
│   ├── risk_data_loader.py
│   ├── feature_engineering.py
│   ├── freight_model.py
│   ├── train.py
│   ├── train_risk_model.py
│   ├── tune_risk_model.py
│   ├── feature_selection.py
│   ├── predict_freight.py
│   └── predict_risk.py
│
└── assets/
```

---

# 📊 Screenshots

## Home Page

![Home](assets/home.png)

---

## Freight Prediction

![Freight](assets/freight_prediction.png)

---

## Invoice Risk Detection

![Risk](assets/risk_high.png)

---

# ⚙ Installation

Clone the repository

```bash
git clone <repository-url>
```

Move into the project

```bash
cd vendor_invoice_project
```

Create virtual environment

```bash
python -m venv venv
```

Activate virtual environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶ Run the Application

```bash
streamlit run app.py
```

---

# 📈 Results

| Module | Model | Performance |
|---------|-------|------------|
| Freight Prediction | Linear Regression | R² = 97% |
| Invoice Risk Detection | Random Forest | F1 = 97.3% |

---

# 🔮 Future Improvements

- REST API using FastAPI
- Docker Containerization
- Cloud Deployment
- Explainable AI using SHAP
- Real-time Invoice Monitoring

---

# 👨‍💻 Author

**Deep Shirude**

Electronics & Telecommunication Engineering

Pune Institute of Computer Technology (PICT)

Interested in Machine Learning, Data Analytics and Backend Development.