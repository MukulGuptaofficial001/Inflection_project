import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns   
from wordcloud import WordCloud, STOPWORDS

df = pd.read_csv("netflix_titles.csv", encoding="latin1")
#print(df) 
""" we can print whole data set by removing the upper comment and changing it to code """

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
""" we will print stats of whole data set  """
print(df.describe(include='all'))

#checking duplicate values 
print("\nDuplicate values :")
print(df.duplicated().sum())

df.drop(columns=['description'], inplace=True)
print(df.shape)
#now shape will be different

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
#for movies
df['duration_minutes']=df.apply(lambda x: int(x['duration'].split(' ')[0])
                                 if isinstance(x['duration'],str) and 'min' in x['duration'] 
                                 else np.nan, axis=1)
#for shows
df['seasons']=df.apply(lambda x: int(x['duration'].split(' ')[0])
                                 if isinstance(x['duration'],str) and 'Season' in x['duration'] 
                                 else np.nan, axis=1)

#binary function
df['Is_Recent'] = (df['release_year'] >= 2015).astype(int)

#Task 3: Exploratory Data Analysis (EDA) with Visualization
#Objective:
# Generate visual insights into content distribution, popularity patterns, and seasonal trends.

# univariable analysis
#here have a categorical column (type) with only two possible values ("Movie" or "TV Show").
#count plot simply tallies how many rows belong to each category
#ploting a count plot of type (movies vs tv shows)
#this graph shows the class balance.
plt.figure(figsize=(10,6))
sns.countplot(x='type', data=df)
plt.title('Movies vs TV Shows')
plt.show()

#histogram of release year
# here as we know release_year is a continuous numerical variable
# and histogram groups these years into "bins" (e.g., 2010-2012, 2012-2014) and counts how many titles fall into each bin.
plt.figure(figsize=(10,6))
sns.histplot(df['release_year'], bins = 30 ,kde=False)
plt.title('Release Years')
plt.xlabel('Release Year')
plt.ylabel('Count')
plt.show()

""" bivariable analysis """

#bar plot for Number of releases per country (top 10 only)
#in our country column has too many unique values (hundreds).
# so plotting all of them would make the graph unreadable.
#so for plotting graph first of all we calculate frequencies (value_counts()).
#then we select only the top 10 most frequent countries (head(10)).
#and then we map Country names to the X-axis and Counts to the Y-axis
top_countries = df['country'].value_counts().head(10).reset_index()
top_countries.columns = ['country', 'count'] # Rename for clarity

plt.figure(figsize=(10,6))
sns.barplot(x='country', y='count', data=top_countries)
plt.title('Number of releases per country (Top 10)')
plt.xlabel('Country')
plt.ylabel('Number of Releases')
plt.xticks(rotation=45) # Rotates labels so they are readable
plt.show()

#Boxplot: Compare duration_minutes between movies from recent vs older years(Is_Recent)
moviesdf = df[df['type'] == 'Movie']
plt.figure(figsize=(10,6))
#here we want to compare the distribution of a number (duration_minutes) across two different groups (Is_Recent = 1 and Is_Recent = 0).

#as we know box Plot shows the Median (middle line), the Interquartile Range (the box), and Outliers (the dots).
sns.boxplot(x='Is_Recent', y='duration_minutes', data=moviesdf)
plt.title('comparision of Duration minutes between movies from recent vs older years')
plt.xlabel('Is_Recent (1=yes , 0= no)')
plt.ylabel('Duration in  minutes')
plt.show()

""" bonus task """
#correlation matrixWord cloud of the “genres” (aka listed_in) column
#we know that listed_in column contains text strings (e.g., "Comedies, Dramas").
# and standard charts can't plot raw text.
# so word Cloud counts the frequency of every individual word in that column. 
# and the size of the word corresponds to its frequency.
plt.figure(figsize=(10,6))
text = ' '.join(df['listed_in'].dropna().astype(str).tolist())
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
plt.figure(figsize=(10,6))
plt.imshow(wordcloud, interpolation='bilinear')
plt.title('Word Cloud of Genres')
plt.axis('off')
plt.show()

#correlation matrix
numeric_cols = ['release_year', 'duration_minutes', 'seasons', 'Is_Recent']
#for this we calculate the Pearson Correlation Coefficient between every pair of numerical columns.

# 1.0: Perfect positive correlation (as X goes up, Y goes up).

# -1.0: Perfect negative correlation (as X goes up, Y goes down).

# 0: No relationship.
plt.figure(figsize=(10,6))
sns.heatmap(df[numeric_cols].corr(), annot=True, cmap='coolwarm',fmt='.2f')
plt.title('Correlation Matrix')
plt.show()
print('ASSINGMENT COMPLETED')