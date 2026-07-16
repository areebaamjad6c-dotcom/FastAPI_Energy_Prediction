# Steel Industry Energy Consumption Prediction using PCA and FastAPI

## Project Overview
The project consists of two main parts:
1. Applying Principal Component Analysis (PCA) for dimensionality reduction while maintaining prediction performance.
2. Deploying the trained machine learning model using FastAPI with an interactive web dashboard and real-time prediction interface.

## Part 1: Dimensionality Reduction (PCA)
The dataset from Week 2 was used to perform Principal Component Analysis (PCA).

### Tasks Performed
- Standardized the dataset using StandardScaler.
- Applied PCA to all features.
- Generated Scree Plot.
- Generated Cumulative Explained Variance Plot.
- Selected components explaining 95% of variance.
- Trained Random Forest Regression using:
  - Original features
  - 3 PCA Components
  - 95% Variance PCA Components
- Compared model performance using RMSE and R² Score.
- Created PCA Loading Heatmap to analyze feature contributions.

## PCA Results:

### Scree Plot
![Scree Plot](images/scree_plot.png)

Shows the explained variance ratio of each principal component.

### Cumulative Explained Variance
![Cumulative Explained Variance](images/cumulative_explained_variance.png)

This plot was used to determine the number of principal components required to retain approximately 95% of the total variance.

### PCA Loading Heatmap
![PCA Loading Heatmap](images/heatmap.png)

Visualizes the contribution of the original features to the first three principal components.

## Part 2: FastAPI Dashboard
A FastAPI web application was developed to deploy the trained model.
### Features
- Home Page
- Dashboard Page
- Energy Consumption Prediction Page
- Interactive Navigation
- Real-time Prediction
- Visualization Dashboard

## Dashboard Visualizations
The dashboard includes:
- Average Energy Consumption by Hour
- Energy Consumption by Load Type
- Correlation Heatmap
It also displays:
- Model Used
- Dataset Size
- Model Accuracy (R² Score)

### Home Page
The home page provides an introduction to the project along with navigation to the Dashboard and Prediction pages.

<p align="center">
  <img src="images/homepage.png" alt="Home Page" width="900">
</p>

### Dashboard
The dashboard presents key information about the trained machine learning model, dataset statistics, and visualizations including energy consumption trends and the correlation heatmap.

<p align="center">
  <img src="images/dashboard.png" alt="Dashboard" width="900">
</p>

### Prediction Page
Users can enter operating conditions to predict the electrical energy consumption of the steel manufacturing plant using the trained Random Forest model.

<p align="center">
  <img src="images/prediction_page.png" alt="Prediction Page" width="900">
</p>

## Running the Project
Install the required packages:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
uvicorn main:app --reload
```

Open your browser:

```
http://127.0.0.1:8000
```
## Project Structure
```text
FastAPI_Energy_Prediction/
│
├── images/
│   ├── comparisons.png
│   ├── cumulative_explained_variance.png
│   ├── dashboard.png
│   ├── heatmap.png
│   ├── homepage.png
│   ├── prediction_page.png
│   └── scree_plot.png
│
├── notebooks/
│   └── week3 pca.ipynb
│
├── static/
│   ├── style.css
│   ├── energy.png
│   ├── correlation_heatmap.png
│   ├── energy_by_hour.png
│   └── energy_by_load_type.png
│
├── templates/
│   ├── index.html
│   ├── dashboard.html
│   └── predict.html
│
├── main.py
├── model.joblib
├── requirements.txt
├── README.md
├── .gitignore
└── .gitattributes
```

## Model

- Algorithm: Random Forest Regression
- Dimensionality Reduction: Principal Component Analysis (PCA)
- Deployment: FastAPI

## Author

Areeba Amjad
AI/ML Internship – Week 3