# 🏦 Loan Approval Prediction System

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)

A modern, machine learning-powered web application that instantly predicts whether a loan application will be approved or rejected based on user financial details.

### 🚀 **[Try the Live App Here!](https://loan-prediction-app-2ktg98nzkcuzfynhde2rmu.streamlit.app/)**

---

## 🌟 Overview

The **Loan Approval Prediction System** is designed to automate the loan eligibility process based on customer details. By providing key financial metrics such as Age, Income, Loan Amount, Credit Score, and Employment Type, the underlying Machine Learning model evaluates the risk and immediately outputs a decision. 

This project features a completely custom-styled **Streamlit** user interface, abandoning the default look for a sleek, glass-morphism aesthetic with responsive layouts and beautifully designed result cards.

## ✨ Features

- **Real-Time Predictions**: Get instant loan approval or rejection feedback using an embedded Machine Learning model.
- **Beautiful & Modern UI**: Built with Streamlit but styled with extensive custom CSS for a premium, centered, and responsive user experience.
- **Robust Data Handling**: Automatically handles missing values and encodes categorical data on the fly.
- **Input Validation**: Ensures all financial inputs are realistic (e.g., minimum age of 18, valid credit score ranges).

## 🛠️ Tech Stack

- **Frontend/Backend**: [Streamlit](https://streamlit.io/) (Python)
- **Machine Learning**: [Scikit-Learn](https://scikit-learn.org/) (`RandomForestClassifier`)
- **Data Manipulation**: [Pandas](https://pandas.pydata.org/)
- **Styling**: Custom CSS (Flexbox, CSS Grid, Inter Font)

## 🧠 Model Details

The application is powered by a **Random Forest Classifier** trained on `loan_approval.csv`.
- **Features Used**: `Age`, `Income`, `Loan_Amount`, `Credit_Score`, `Employment_Type` (Salaried, Self-Employed, Unemployed).
- **Preprocessing**: 
  - Missing numeric values are imputed using the **median**.
  - Missing categorical values are imputed using the **mode**.
  - Categorical text features are encoded using `LabelEncoder`.

## 🚀 Installation & Setup

Want to run this project locally on your machine? Follow these simple steps:

### Prerequisites
Make sure you have **Python 3.8+** installed on your machine.

### 1. Clone the Repository
```bash
git clone https://github.com/YogeshS-shanmugam/Loan-Prediction-app.git
cd Loan-Prediction-app
```

### 2. Install Dependencies
Install the required Python packages using `pip`:
```bash
pip install -r requirements.txt
```

### 3. Run the App
Launch the Streamlit server:
```bash
streamlit run app.py
```
*The application will automatically open in your default web browser at `http://localhost:8501`.*

## 💡 Usage

1. Open the application in your browser.
2. Fill out the applicant details form on the right-hand side.
3. Click the **Predict** button.
4. The system will process your inputs and instantly display a green **"Loan Approved"** or red **"Loan Not Approved"** badge.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!
Feel free to check out the [issues page](https://github.com/YogeshS-shanmugam/Loan-Prediction-app/issues) if you want to contribute.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is open-source and available under the [MIT License](LICENSE).
