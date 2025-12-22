import pandas as pd

data = {
    "name":['ram',"ee","ew"],
    "age" : [10,23,34],
    "citty":['fwe','frgr','3gr']
}

df =pd.DataFrame(data)
print(df)

#df.to_csv("output.csv")
#df.to_json("output.json")
df.to_excel("output.xlsx" , index=False) #doubt

