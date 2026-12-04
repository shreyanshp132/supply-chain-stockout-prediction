import psycopg2
import os
from dotenv import load_dotenv
import pandas as pd
import numpy as np
load_dotenv()
db_url= os.getenv('database_url')
conn=psycopg2.connect(db_url)
cursor=conn.cursor()
query="""
select city, date, precipitation_sum from weather_data order by city, date;
"""
df=pd.read_sql_query(query,conn)
city_order={'mumbai':500,'delhi':500,'lucknow':200,'jaipur':200,'ujjain':80,'mysuru':80}
df['base_level']=df['city'].map(city_order)
df['date']=pd.to_datetime(df['date'])
day_number = (df['date'] - df['date'].min()).dt.days
fraction=day_number/365
df['growth']=1+0.15*fraction
print(df['growth'].min())
print(df['growth'].max())
cursor.close()
conn.close()