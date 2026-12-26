# E-Commerce Customer Intelligence Platform

## Project Overview
An end-to-end customer intelligence platform that analyzes e-commerce transactions, segments customers, predicts customer churn using machine learning, and integrates predictions into Power BI.

## Objectives
- Analyze customer purchasing behavior.
- Perform RFM analysis and customer segmentation.
- Predict customer churn using XGBoost.
- Expose churn predictions through a Flask API.
- Connect model predictions to Power BI for business reporting.

## Technology Stack
- **Python:** Data cleaning, analysis and machine learning
- **Pandas, NumPy:** Data processing
- **Scikit-learn, XGBoost:** Churn prediction
- **MySQL:** Data storage and SQL analysis
- **Flask:** Prediction API
- **Power BI:** Business intelligence and visualization
- **Jupyter Notebook:** Development and experimentation

## Project Workflow
1. Data understanding and cleaning.
2. Exploratory data analysis.
3. SQL-based data validation and revenue analysis.
4. RFM analysis and customer segmentation.
5. Customer churn modelling using XGBoost.
6. Flask API development for individual and bulk predictions.
7. Power BI integration with the bulk prediction API.

## Model Features
The existing churn model uses:
- Frequency
- Monetary

The API returns:
- Customer ID
- Churn prediction
- Churn probability
- Churn status

## Power BI Integration
Power BI sends customer records to the Flask bulk prediction endpoint:

`POST /predict_bulk`

The API returns predictions for each customer, which Power Query loads into the Power BI data model.

## Run the Flask Application

Activate your Python virtual environment and run:

```bash
python app.py
```

Open:

`http://127.0.0.1:5000`

Keep the Flask server running while refreshing the Power BI prediction query.

## Project Status
- Data preparation completed.
- SQL analysis completed.
- RFM analysis and segmentation completed.
- Churn model trained.
- Flask prediction API working.
- Bulk customer prediction API tested.
- Power BI integration tested with 3,480 customer records.
- Power BI refresh tested successfully.

## Future Improvements
- Deploy the Flask API to a hosted environment.
- Configure secure API access.
- Automate scheduled data and prediction refreshes.
- Monitor model performance over time.

---
**Project:** E-Commerce Customer Intelligence Platform