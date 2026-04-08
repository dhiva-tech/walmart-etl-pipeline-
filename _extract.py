#importing dependencies 
import pandas as pd


def extract_data(file_path='Walmart.csv'):
      try:
         df=pd.read_csv(file_path,encoding_errors='ignore')
         return df
      except Exception as e:
           print("error while reading file:",e)