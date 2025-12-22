import pandas as pd

data = {
    "name":['ram',"ee","ew"],
    "age" : [None,23,34],
    "citty":['fwe','None','3gr'],
    "Salary" :[None,554343,53432]
}

df =pd.DataFrame(data)

print(df)

df["Bonus"] = df['Salary'] * 0.1
print(df)

# using insert method
#df.insert(loc, "column name , thoda sa data")
df.insert(0,"employee_data" , [23,14,82] )
print(df)

#.loc[] kisi cell,row, cloumn ko acces karke usko modify kar sakte ha 
#df.loc[row_indexn_no , 'column name']=new_value
df.loc[0,'Salary'] = 55000
print(df)

#sabka sath sabka vikaas 10%increment
df['Salary'] = df['Salary'] * 1.10
print(df)

#agar kisi cloumn ko use karke dusra cloumn banaho tho 
df['salary_1'] = df['Salary'] * 1.20
print(df)

#df.drop(column = ["columnname"] , implace=true{yeh isliye likh rhe ha taki jo real data set hauss mehi change ho jaye na ki alsg se koi aor data set bane})
#phele kuch crazy sa bana lete ha
df['crazy'] = df['salary_1'] * 50
print(df)

# abb jayada hi crazy ho gya 
# so hata dete ha and salary_1 ko bhi nikal dete ha
#ek baat ha ki true and flase ka phele letter capital hona chaiye
df.drop( columns = ["crazy","salary_1"], inplace = True )
print(df)


#abb missing data ko kaisa manage karte ha
#NaN( NOT a number )
#None (for object data types )
#sum bata ta ha ki kitni missing value ha

print(df.isnull().sum())

#fill value
df.fillna(0 , inplace = True )
print (df)

#ya fhir koi calculated value bhi daal sakte ha
df['age'].fillna(df['age'].mean(),inplace=True)

