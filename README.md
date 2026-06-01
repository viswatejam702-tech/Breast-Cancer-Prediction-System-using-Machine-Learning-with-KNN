# 🩺 Breast Cancer Prediction System

## Overview

The Breast Cancer Prediction System is an end-to-end Machine Learning application developed to predict whether a breast tumor is **Benign (B)** or **Malignant (M)** using diagnostic measurements extracted from breast cancer datasets.

The project demonstrates a complete Data Science workflow including data preprocessing, feature engineering, exploratory data analysis, machine learning model development, hyperparameter tuning, model evaluation, and deployment through an interactive Streamlit dashboard.

---

## Project Objectives

* Perform data cleaning and preprocessing
* Conduct exploratory data analysis (EDA)
* Train multiple machine learning models
* Compare model performance
* Optimize KNN using hyperparameter tuning
* Evaluate models using advanced metrics
* Deploy a real-time prediction dashboard
* Create a production-ready ML workflow

---

## Dataset Information

Dataset: Breast Cancer Wisconsin Diagnostic Dataset

### Features

The dataset contains 30 diagnostic features including:

* Radius Mean
* Texture Mean
* Perimeter Mean
* Area Mean
* Smoothness Mean
* Compactness Mean
* Concavity Mean
* Concave Points Mean
* Symmetry Mean
* Fractal Dimension Mean

and additional standard error and worst-case measurements.

### Target Variable

| Label | Meaning   |
| ----- | --------- |
| 0     | Benign    |
| 1     | Malignant |

---

## Technology Stack

### Programming Language

* Python

### Data Processing

* NumPy
* Pandas

### Data Visualization

* Matplotlib
* Seaborn

### Machine Learning

* Scikit-Learn

### Deployment

* Streamlit

### Model Persistence

* Joblib

---

## Machine Learning Pipeline

### 1. Data Collection

Load and validate dataset.

### 2. Data Cleaning

* Remove unnecessary columns
* Handle missing values
* Validate feature integrity

### 3. Data Preprocessing

* Label Encoding
* Feature Scaling
* Data Standardization

### 4. Exploratory Data Analysis

* Target Distribution
* Correlation Heatmap
* Feature Relationships
* Statistical Analysis

### 5. Feature Engineering

* Feature Selection
* Scaling using StandardScaler

### 6. Model Development

#### K-Nearest Neighbors (Primary Model)

Features:

* Distance-based classification
* Hyperparameter optimization
* High prediction accuracy

#### Decision Tree

Features:

* Rule-based classification
* Interpretability
* Fast prediction

#### Random Forest

Features:

* Ensemble learning
* Feature importance analysis
* Reduced overfitting

---

## Hyperparameter Optimization

GridSearchCV was used to optimize:

* Number of Neighbors
* Distance Metrics
* Weight Functions

Parameters Tested:

```python
{
  'n_neighbors':[3,5,7,9,11,13],
  'weights':['uniform','distance'],
  'metric':['euclidean','manhattan']
}
```

---

## Evaluation Metrics

The project evaluates models using:

### Classification Metrics

* Accuracy
* Precision
* Recall
* F1 Score

### Error Metrics

* Mean Squared Error (MSE)
* Root Mean Squared Error (RMSE)

### Performance Metrics

* ROC Curve
* AUC Score
* True Positive Rate (TPR)
* False Positive Rate (FPR)

### Visualization Metrics

* Confusion Matrix
* Feature Importance
* ROC-AUC Visualization

---

## Model Performance

Models Evaluated:

1. K-Nearest Neighbors
2. Decision Tree
3. Random Forest

The best-performing model is automatically selected based on evaluation metrics.

---

## Project Structure

```text
BreastCancerPrediction/
│
├── app.py
├── requirements.txt
├── knn_model.pkl
├── scaler.pkl
├── KNNAlgorithmDataset.csv
│
├── notebooks/
│   └── BreastCancerPrediction.ipynb
│
├── images/
│   ├── roc_curve.png
│   ├── confusion_matrix.png
│   └── feature_importance.png
│
└── README.md
```

---

## Running the Project

### Clone Repository

```bash
git clone <repository-url>
cd BreastCancerPrediction
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Streamlit Application

```bash
streamlit run app.py
```

---

## Streamlit Dashboard Features

* Real-time prediction
* User-friendly interface
* Probability estimation
* Cancer diagnosis visualization
* Interactive inputs
* Fast inference

---

## Key Visualizations

### Correlation Heatmap

Analyzes relationships between diagnostic features.

### Confusion Matrix

Displays classification performance.

### ROC Curve

Evaluates classification threshold performance.

### Feature Importance

Identifies the most influential features.

---

## Future Enhancements

* Deep Learning Models
* XGBoost Integration
* LightGBM Support
* Explainable AI (SHAP)
* Flask REST API
* Docker Deployment
* AWS Cloud Deployment
* Real-Time Database Integration
* Medical Decision Support System

---

## Learning Outcomes

This project demonstrates:

* Machine Learning Fundamentals
* Data Science Workflow
* Feature Engineering
* Hyperparameter Optimization
* Model Evaluation
* MLOps Basics
* Web Deployment
* Production ML Practices

---

## Author

**M Viswa Teja Reddy**

Machine Learning | Data Science | Artificial Intelligence | Full Stack Development

---

## License

This project is intended for educational, research, and portfolio purposes.
