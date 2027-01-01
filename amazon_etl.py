import requests 
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os
load_dotenv()


#extract phase
api_key = os.getenv("API_KEY")
url = f'https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol=AMZN&apikey={api_key}'
r=requests.get(url).json()
print("got the data throug api")

#transform phase 
def transform(r):
    data =r["Time Series (Daily)"]
    df=pd.DataFrame(data)
    print("converted")
    df=df.T
    df=df.rename(columns={"1. open":"open","2. high":"high","3. low":"low","4. close":"close","5. volume":"volume"})
    df=df.astype({"open":float,"close":float,"high":float,"volume":int,"low":float})
    
    df["daily_pl"] = df["close"] - df["open"]
    df["symbol"] = "AMZN"
    print(df.info())
    return df




def load(a):
    db_password = os.getenv("DB_PASSWORD")
    connections = create_engine(f"postgresql://postgres:{db_password}@localhost:5432/stocks")
    a.index.name = "date"
    a.to_sql("amazon_stock", connections, if_exists="append", index=True)
    print("loaded")



a=transform(r)
load(a)
print("finally done")
