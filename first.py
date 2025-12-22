import pandas as pd

#read dat from an csv file into a dataframe
#df = pd.read_csv("sales_data_sample.csv", encoding="latin1")
df = pd.read_json("sample_Data.json")
print(df)
#gcsfs
