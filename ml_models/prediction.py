import xgboost as xgb
import pandas as pd
from sqlalchemy import create_engine

def train_predictive_model():
    engine = create_engine('postgresql://user:password@localhost:5432/analyticsdb')
    data = pd.read_sql('SELECT * FROM customer_segments', engine)
    
    X = data[['page_views', 'support_tickets', 'response_time', 'cluster']]
    y = data['churn_label']
    
    model = xgb.XGBClassifier(use_label_encoder=False, eval_metric='logloss')
    model.fit(X, y)
    
    # Save model
    import joblib
    joblib.dump(model, 'models/xgb_customer_churn.model')
