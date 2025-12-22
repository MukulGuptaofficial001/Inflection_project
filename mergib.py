import pandas as pd
#merging dataframes
"""
pd.merge(df1, df2, on="Column_Name",how="type of join")
inner 
outer 
left
right
"""
df_customers = pd.DataFrame({
    'customerId':[1,2,3,4],
    'name':['ram','shyam','suresh','abee']
})
df_customers2 = pd.DataFrame({
    'customerId':[5,6,7,8],
    'name':['ram2','shyam2','suresh2','abee2']
})

df_orders = pd.DataFrame({
    'customerId':[1,2,3,5],
    'Amount':[233,899,567,678]
})

#merge
df_merged = pd.merge(df_customers , df_orders, on = "customerId", how = "inner")
print(df_merged)

#with outer merge
df_merged = pd.merge(df_customers , df_orders, on = "customerId", how = "outer")
print(df_merged)

#with left merge 
df_merged = pd.merge(df_customers , df_orders, on = "customerId", how = "left" )
print(df_merged)

#with right merge 
df_merged = pd.merge(df_customers , df_orders, on = "customerId", how = "outer")
print(df_merged)

#concatination
"""
vertically (rowwise)
horizontally (column wise)
pd.concat([df1,df2,....], axis=0/1 , ignore_index=True)
yaha df 1 , df2 apni list of dataframe hote jinko hame concat karni ha 
axis = 0  row wise
axis = 1 column wise
ignore_index = true  naya index banata ha
ignore_index = false purana index rakhta ha
default index false matlb verticla hi hota ha 
"""
df_concat = pd.concat([df_customers , df_customers2] , axis = 0 , ignore_index= True)
print(df_concat)

df_concat = pd.concat([df_customers , df_customers2] , axis = 1 , ignore_index= True)
print(df_concat)


