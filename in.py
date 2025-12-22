import pandas as pd

data = {
    "name":['ram',"ee","ew"],
    "age" : [10,23,34],
    "citty":['fwe','frgr','3gr'],
    "Salary" :[76171,554343,53432]
}

df =pd.DataFrame(data)

print(' sample dataframe ')
#print(df.describe())
#print(df.info())
print(df)
print(df["name"])
City = df['citty']
print(City)

# multiple column selection 
subset =df[["name","citty"]]
print ('\n subset with name and city')
print(subset)

#rows filter
salary_compare = df[df['Salary']>500000]
print('pase wale log')
print(salary_compare)

#multiple filters

filtered = df[(df['Salary']>500000) | (df['age']>25)]
print('pase wale log')
print(filtered)

#and condn
filtered_or = df[ ( df [ 'Salary']>50000 ) & ( df["age"]>20 ) ]
print('paisa')
print(filtered_or)

