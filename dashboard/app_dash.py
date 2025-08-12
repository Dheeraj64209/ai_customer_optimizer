import dash
from dash import dcc, html
import plotly.express as px
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine('postgresql://user:password@localhost:5432/analyticsdb')
data = pd.read_sql('SELECT * FROM customer_segments', engine)

app = dash.Dash(__name__)

fig = px.scatter(data, x='page_views', y='response_time', color='cluster',
                 title='Customer Behavior Clusters')

app.layout = html.Div([
    html.H1("Customer Journey Optimizer Dashboard"),
    dcc.Graph(figure=fig)
])

if __name__ == '__main__':
    app.run_server(debug=True)
