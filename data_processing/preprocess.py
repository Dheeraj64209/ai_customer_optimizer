import pandas as pd
from pyspark.sql import SparkSession

def run_etl():
    # Initialize Spark session
    spark = SparkSession.builder.appName("CustomerJourneyETL").getOrCreate()
    
    # Load raw data from CSV or database
    web_data = spark.read.csv('/data/web_logs.csv', header=True)
    crm_data = spark.read.format('jdbc').options(
        url='jdbc:postgresql://localhost:5432/crmdb',
        dbtable='customers',
        user='user',
        password='password').load()
    
    # Basic cleaning and join
    web_df = web_data.toPandas()
    crm_df = crm_data.toPandas()
    combined = pd.merge(web_df, crm_df, on='customer_id', how='inner')
    
    # Save cleaned data back to PostgreSQL
    from sqlalchemy import create_engine
    engine = create_engine('postgresql://user:password@localhost:5432/analyticsdb')
    combined.to_sql('customer_journey', engine, if_exists='replace', index=False)
    
    spark.stop()
