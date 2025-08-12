import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import plotly.express as px

engine = create_engine('postgresql://user:password@localhost:5432/analyticsdb')
data = pd.read_sql('SELECT * FROM customer_segments', engine)

st.title("Customer Journey Optimizer")

fig = px.scatter(data, x='page_views', y='response_time', color='cluster',
                 title='Customer Behavior Clusters')
st.plotly_chart(fig)
