import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns   
from wordcloud import WordCloud, STOPWORDS

# Reading the file
df = pd.read_csv("netflix_titles.csv", encoding="latin1")

#printing first 10 rows
print(df.head(10))

print("our shape is : ",df.shape)

#now check data types 
print("\nDataFrame info (data types) :")
print(df.info())

#now checking null values 
print("\nNull values :")
print(df.isnull().sum())

#basic stats
print("\nDataFrame descriptive statistics:")
print(df.describe(include='all'))

#checking duplicate values 
print("\nDuplicate values :")
print(df.duplicated().sum())

df.drop(columns=['description'], inplace=True)
print(df.shape)

# task 2 

"""
data cleaning and feature  engeniering
objective = = clean incomplete records and creating new features 
"""

#checking null value using isnull() null values 
print(df.isnull().sum())

#filling empty space
# with unknown
df['country'] = df['country'].fillna('unknown')

#with no director
df['director'] = df['director'].fillna('No Director listed')

#extracting new numeric column from the duration feild
#FIX: We must check if x['duration'] is a string (str) before checking if 'min' is in it.
#If we don't check isinstance(..., str), it crashes on NaN values.

#for movies (Renamed to 'duration_minutes' to match Task 3 requirements)
df['duration_minutes'] = df.apply(lambda x: int(x['duration'].split(' ')[0]) 
                                  if isinstance(x['duration'], str) and 'min' in x['duration'] 
                                  else np.nan, axis=1)

#for shows (Renamed to 'seasons' to match Task 3 requirements)
df['seasons'] = df.apply(lambda x: int(x['duration'].split(' ')[0]) 
                         if isinstance(x['duration'], str) and 'Season' in x['duration'] 
                         else np.nan, axis=1)

#binary function
#FIX: Renamed to 'Is_Recent' (Capital I, underscore) to match the variable used in Task 3
df['Is_Recent'] = (df['release_year'] >= 2015).astype(int)


#Task 3: Exploratory Data Analysis (EDA) with Visualization
#Objective:
# Generate visual insights into content distribution, popularity patterns, and seasonal trends.

# univariable analysis
#ploting a count plot of type (movies vs tv shows)
plt.figure(figsize=(10,6))
sns.countplot(x='type', data=df)
plt.title('Movies vs TV Shows')
plt.show()

#histogram of release year
plt.figure(figsize=(10,6))
sns.histplot(df['release_year'], bins = 30 ,kde=False)
plt.title('Release Years')
plt.xlabel('Release Year')
plt.ylabel('Count')
plt.show()

""" bivariable analysis """

#bar plot for Number of releases per country (top 10 only)
top_countries = df['country'].value_counts().head(10).reset_index()
top_countries.columns = ['country', 'count'] # Rename for clarity

plt.figure(figsize=(10,6))
sns.barplot(x='country', y='count', data=top_countries)
plt.title('Number of releases per country (Top 10)')
plt.xlabel('Country')
plt.ylabel('Number of Releases')
plt.xticks(rotation=45) 
plt.show()

#Boxplot: Compare duration_minutes between movies from recent vs older years(Is_Recent)
moviesdf = df[df['type'] == 'Movie']
plt.figure(figsize=(10,6))

#FIX: Updated column names to match what we created in Task 2
sns.boxplot(x='Is_Recent', y='duration_minutes', data=moviesdf)
plt.title('comparision of Duration minutes between movies from recent vs older years')
plt.xlabel('Is_Recent (1=yes , 0= no)')
plt.ylabel('Duration in  minutes')
plt.show()

""" bonus task """
#correlation matrixWord cloud of the “genres” (aka listed_in) column
plt.figure(figsize=(10,6))
#FIX: Added .astype(str) to avoid crash if there are empty rows
text = ' '.join(df['listed_in'].dropna().astype(str).tolist())
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
plt.figure(figsize=(10,6))
plt.imshow(wordcloud, interpolation='bilinear')
plt.title('Word Cloud of Genres')
plt.axis('off')
plt.show()

#correlation matrix
numeric_cols = ['release_year', 'duration_minutes', 'seasons', 'Is_Recent']

plt.figure(figsize=(10,6))
sns.heatmap(df[numeric_cols].corr(), annot=True, cmap='coolwarm',fmt='.2f')
plt.title('Correlation Matrix')
plt.show()