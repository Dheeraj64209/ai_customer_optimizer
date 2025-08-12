from sklearn.cluster import KMeans
import pandas as pd
from sqlalchemy import create_engine

def run_clustering():
    engine = create_engine('postgresql://user:password@localhost:5432/analyticsdb')
    data = pd.read_sql('SELECT * FROM customer_journey', engine)
    
    features = data[['page_views', 'support_tickets', 'response_time']]
    kmeans = KMeans(n_clusters=5, random_state=42)
    clusters = kmeans.fit_predict(features)
    
    data['cluster'] = clusters
    data.to_sql('customer_segments', engine, if_exists='replace', index=False)
