🚢 Titanic Survival Prediction using Logistic Regression

📌 Project Overview

This project focuses on predicting whether a passenger survived the Titanic disaster using Logistic Regression, a supervised machine learning algorithm used for classification problems.

The project demonstrates the complete machine learning pipeline, including data preprocessing, model training, evaluation, and collaborative development using GitHub.

---

👥 Team Members

Sr. No| Role| Responsibility
1| N Haritha| Project integration, GitHub management, README
2| Patel Dev Jigneshkumar| Data Loading & Exploration
3| N Haitha| Data Cleaning
4| Mayank Gavaskar| Data Encoding
5| Patel Ansh Shaileshkumar| Model Training
6|Eswar Reddy | Evaluation
7|Meetkumar|Visualization
---

🎯 Problem Statement

The objective of this project is to build a machine learning model that predicts whether a passenger survived the Titanic disaster based on features such as age, gender, passenger class, fare, and embarkation point.

---

📂 Dataset Description

The dataset used is the Titanic dataset, which contains passenger information such as:

- PassengerId
- Pclass (Passenger Class)
- Name
- Sex
- Age
- SibSp (Siblings/Spouses aboard)
- Parch (Parents/Children aboard)
- Ticket
- Fare
- Cabin
- Embarked
- Survived (Target Variable)

---

⚙️ Technologies Used

- Python 🐍
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Git & GitHub

---

🔄 Project Workflow

1️⃣ Data Loading & Exploration

- Loaded dataset using Pandas
- Analyzed structure using ".info()", ".describe()"
- Identified missing values

---

2️⃣ Data Cleaning

- Removed irrelevant columns: "Name", "Ticket", "Cabin"
- Handled missing values:
  - Age → Filled with mean
  - Embarked → Filled with mode

---

3️⃣ Data Preprocessing (Encoding)

- Converted categorical data into numerical format:
  - Sex → Label Encoding
  - Embarked → Label Encoding

---

4️⃣ Train-Test Split

- Split dataset into training and testing sets
- Ratio used: 80% training / 20% testing

---

5️⃣ Model Development

- Applied Logistic Regression
- Trained the model using training data

---

6️⃣ Model Evaluation

Model performance was evaluated using:

- Accuracy Score
- Confusion Matrix
- Classification Report

---

📊 Results

The model successfully predicted passenger survival with a good level of accuracy.

- The confusion matrix shows correct and incorrect predictions
- The classification report provides precision, recall, and F1-score

---

📈 Visualization

- Survival count plot
- Gender vs Survival comparison

These visualizations help in understanding patterns in the dataset.

---

🔗 GitHub Collaboration

- Repository created by Team Leader
- Each member worked on separate branches
- Pull requests were created and reviewed
- Final code was merged after validation

---

🧠 Key Learnings

- Data preprocessing is crucial for model performance
- Logistic Regression is effective for binary classification
- Team collaboration using GitHub improves workflow efficiency

---

✅ Conclusion

This project demonstrates how machine learning techniques can be applied to real-world classification problems. Logistic Regression proved to be a simple yet powerful algorithm for predicting Titanic survival outcomes.

---

📌 Future Improvements

- Use advanced models (Random Forest, XGBoost)
- Perform hyperparameter tuning
- Add more feature engineering

---

📎 Submission Details

- Assignment: Data Preprocessing & Model Development
- Subject: Programming for AI
- Model Used: Logistic Regression

---

⭐ This project is developed as part of academic learning and demonstrates collaborative machine learning workflow.
