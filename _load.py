
from sqlalchemy import create_engine

def load_data(df):
   try:
      #establising main connection :
      engine=create_engine("mysql+pymysql://root:root@localhost:3306/walmart_db")
      #load data
      df.to_sql(name='walmart',con=engine,if_exists='replace',index=False)   

      print("data loaded succcesfully")
   except  Exception as e:
      print("error while loading data:",e)