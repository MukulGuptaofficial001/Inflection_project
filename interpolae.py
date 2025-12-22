#df.sort_values(by= ["age","salary"],ascending = True , inplace = True)
import pandas as pd
import numpy as np

data = {
    "name":['ram','shayam','dhanshayam','aditi','hello','world','abee'],
    "age":[45,43,None,66,34,None,65],
    "salary":[566566,644646,None,446446,None,325785,873257],
    "performance":[27,None,56,97,35,87,68]
}
# interposition
# preserve data integrity
# smooth trends , avoid data loss , jaha time imp ho 

df = pd.DataFrame(data)
print(df)

#linear , polynomial , time
df.interpolate(method='linear',axis= 0 , inplace= True)
 
print('before interpolation')
print(df)

df['value'] = df['value'].interpolate(method ="linear")
print('after interpolation')
print(df)

"""
use interpolatiok  when
1-timer series data
2- numeric data with trends 
3 - avoid dropping rows
cons - assumes a pattern which might not possi ble everytime 
- cant be used wiht names or idcards 
"""
#sorting data 
#sorting data in 1 column 
#df.sort_values(by= "column_nsme", True/False, inplace = True)
#ascending = true , false = decending
#inpalce  = true likhne se jo set ha usse hi modify kar ta ha na ki alag se koi naya data set bane
print('sorted data by acending age  ')
df.sort_values(by = "age" , ascending = True , inplace = True)
print(df)


print('sorted data by decending age ')
df.sort_values(by = "age" , ascending = False , inplace = True)
print(df)

##agar 2 column ko ek sath sort kaean ha tho ascending me true (phele wale ke liye), flase(dusre ale ke liye)

df.sort_values(by = ["age","salary"] , ascending = [True,False] , inplace = True)
print('sorted data by age and salary ')
print(df)

#AGGRETION used for counting , summing , finding mean , min , max
#summery statistics of data = provides numeric summary like min max mean etc
"""
 df["column_name"].agg(['min','max','mean','sum'])
"""
avg_salary = df['salary '].mean()
print('avg salary is ' , avg_salary)

# grouping = used to group data based on certain criteria

#basic grouping 
grouped2 = df.groupby("age")["salary"].sum()
print(grouped2)

"""
dr.grouped("age)
age = 62> [45000]
age = 33> [560008 , 543334]
age = 44> [780000 , 433424]

[salary].sum()
age = 62 > [45000]
age = 33> [560008 + 543334] = 1106342
age = 44> [780000 + 433424] = 1213424

"""
# aggreaiton on multiple columns
grouped1 = df.groupby(["age","name"])["salry"].sum()
print(grouped1)

"""
1-sum()
2- mean()
3- count()
4- min()
5 - max()
6 - std() - gives standard deviation

"""

