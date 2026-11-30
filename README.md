# MarketMind AI
### AI-Powered Small-Business Sales Forecasting and Revenue Growth Intelligence Platform

MarketMind AI is a data-driven business intelligence platform designed to help small and medium-sized retail businesses understand sales performance, forecast revenue, analyze customer segments, and make informed business decisions.

Developed as part of the **Infosys Springboard Internship 7.0 (B3)**, the project combines data analytics, machine learning, and an interactive dashboard to turn retail transaction data into actionable business insights.

## Key Features

- **Business Overview:** View important business metrics and sales summaries.
- **Sales Trend Analysis:** Understand revenue patterns and sales performance over time.
- **Revenue Forecasting:** Generate revenue forecasts and compare forecasting models.
- **Forecast Model Performance:** Review model evaluation results.
- **Customer Segmentation:** Group customers based on purchasing behavior.
- **Product Recommendations:** Generate product suggestions using customer purchase patterns.
- **Inventory Recommendations:** Support inventory-related business decisions.
- **Business Reporting:** Download business reports and dashboard data.
- **Role-Aware Access:** Provide dashboard access based on configured user roles.

## Technology Stack

| Component | Technologies |
|---|---|
| Frontend | Streamlit, Python |
| Backend | FastAPI, Uvicorn |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn, XGBoost, Prophet |
| Database | SQLite |
| API Communication | REST APIs, Requests |
| Version Control | Git, GitHub |

## Project Structure

```text
AI-Powered-Small-Business-Sales-Forecasting-and-Revenue-Growth-Intelligence-Platform/
│
├── backend/                  # FastAPI backend and API logic
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   └── app.py                # Streamlit dashboard
│
├── data/                     # Dataset and generated analytical outputs
│
├── db/                       # Database files and schema
│
├── docs/                     # Project documentation
│
├── forecasting_models.py     # Revenue forecasting
├── customer_segmentation.py  # Customer segmentation
├── product_recommendations.py
├── recommendation_engine.py
├── association_rules.py
├── churn_prediction.py
├── anomaly_detection.py
│
└── README.md
```

*The repository may contain additional supporting scripts and files.*

## Getting Started

Follow these steps to run the project locally.

### Prerequisites

- Python 3.10 or later
- pip (Python package installer)
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/springboardmentor160-debug/AI-Powered-Small-Business-Sales-Forecasting-and-Revenue-Growth-Intelligence-Platform.git
```

Navigate to the project directory:

```bash
cd AI-Powered-Small-Business-Sales-Forecasting-and-Revenue-Growth-Intelligence-Platform
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

For Windows:

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r backend/requirements.txt
pip install streamlit pandas requests numpy scikit-learn xgboost prophet
```

Additional dependencies may be required depending on the model modules and the local environment.

### 4. Start the FastAPI Backend

From the project root, run:

```bash
python -m uvicorn backend.main:app --reload
```

The backend will be available at:

- API: http://127.0.0.1:8000
- API documentation: http://127.0.0.1:8000/docs

Keep this terminal running.

### 5. Start the Streamlit Dashboard

Open a second terminal in the project root and run:

```bash
python -m streamlit run frontend/app.py
```

The dashboard will open at the local URL displayed in the terminal, usually:

http://localhost:8501

Keep both terminals running while using the application.

## Machine Learning and Analytics Modules

| Module | Purpose |
|---|---|
| Revenue Forecasting | Predict future revenue using forecasting models |
| Customer Segmentation | Identify groups of customers with similar purchasing behavior |
| Churn Prediction | Estimate customer churn risk |
| Product Recommendations | Suggest products based on purchase patterns |
| Association Rules | Identify relationships between frequently purchased products |
| Anomaly Detection | Identify unusual transaction patterns |

## Model Evaluation

The project uses different evaluation metrics depending on the analytical task.

- **Revenue Forecasting:** MAE, RMSE and R².
- **Customer Segmentation:** Silhouette Score.
- **Churn Prediction:** Accuracy, Precision, Recall, F1-score and ROC-AUC.
- **Product Recommendations:** Precision@K and Recall@K.

Model results depend on the dataset, feature engineering, evaluation method and model configuration. Predictions and recommendations should be treated as decision-support outputs rather than guaranteed business outcomes.

## Application Workflow

1. Retail transaction data is used for analysis.
2. Data is processed and prepared for analytical modules.
3. Machine learning models generate forecasts and customer or product insights.
4. The FastAPI backend provides application data through API endpoints.
5. The Streamlit dashboard presents business analytics and results.
6. Users can explore insights and download available reports.

## Future Enhancements

- Improve forecasting and recommendation accuracy.
- Expand dashboard analytics and reporting.
- Strengthen automated testing and data validation.
- Improve deployment and application scalability.
- Add further business intelligence capabilities.

## Acknowledgement

This project was developed as part of the **Infosys Springboard Internship 7.0 (B3)**.

---

**MarketMind AI — Turning Retail Data into Actionable Business Insights.**