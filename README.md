# AI-Powered Customer Journey Optimizer

An analytics platform that maps end-to-end customer journeys across web, CRM, and support channels, identifies friction points, and delivers real-time improvement recommendations using behavior clustering and predictive analytics.

---

## Features

- Unified data ingestion from multiple sources: web analytics, CRM databases, and support systems  
- Automated ETL workflows using Apache Airflow and Apache Spark  
- Behavior clustering with scikit-learn (KMeans)  
- Predictive analytics using XGBoost for customer churn or action prediction  
- Interactive dashboards built with Plotly Dash and Streamlit  
- Workflow automation and API integrations via n8n low-code platform  

---

## Tech Stack

| Component               | Technology                |
|------------------------|---------------------------|
| Data Processing & ETL   | Apache Spark, Apache Airflow, Pandas, SQLAlchemy |
| Storage                | PostgreSQL                 |
| Machine Learning        | scikit-learn, XGBoost     |
| Dashboard              | Plotly Dash, Streamlit    |
| Workflow Automation    | n8n                       |

---

## Getting Started

### Prerequisites

- Python 3.8+  
- PostgreSQL installed and running  
- Apache Airflow installed and initialized  
- Apache Spark installed  
- n8n installed (optional, for workflow automation)  
- Git

### Installation

1. Clone the repository:

```bash
git clone https://github.com/Dheeraj64209/ai_journey_optimizer.git
cd customer_journey_optimizer
