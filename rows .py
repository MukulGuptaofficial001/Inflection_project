#head(n) then it will read first n rows of the dataframe
#tail(n) then it will read last n rows of the dataframe
#if () left empty then it wil read first 5 rows

import pandas as pd
df = pd.read_json("sample_Data.json")

print('display 10 row')
print(df.head(10))

print('dispaly last 8 rows')
print(df.tail(10))

