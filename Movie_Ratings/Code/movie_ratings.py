import pandas as pd
import matplotlib.pyplot as plt

#Step 1: Load data and clean column names
df = pd.read_csv("Movie_Ratings/Data/movie_ratings.csv")
#Reads data set to file

df.columns = df.columns.str.strip()
#Cleans whitespace from column titles

#Step 2: Create Category column/set values based on conditional (ratings)
df["Category"] = "Average"

df.loc[df["Rating"] >= 7, "Category"] = "Good"
df.loc[df["Rating"] >= 8, "Category"] = "Great"
df.loc[df["Rating"] >= 9, "Category"] = "Excellent"
#.loc["Condition", "Column data to change"] = "What to change it to if condition is true"

#Step 3: Answer these questions
#1. Avg rating of all movies
print("Average Rating: ", df["Rating"].mean())

#2. Movies in each category
print(df["Category"].value_counts())

#3. Highest Rated Movie
'''
sorted_ratings = df.sort_values(by="Rating", ascending=False)
print(sorted_ratings.head(1))
'''
#Would work, but only for the single top rated movie, if there were mutliple same rating wouldn't work

max_rating = df["Rating"].max()
top_rated = df[df["Rating"] == max_rating]
#Correct way to do it, makes a new filtered list of only top rated movies (includes multiple same rated top movies)
print(top_rated)

#4: What Genre has most "Excellent" Movies
only_excellents = df[df["Category"] == "Excellent"] #Filters new dataframe only including "Excellent" movies
excellent_count = only_excellents["Genre"].value_counts() #Counts the values within that list now according to "Genre" (only 1 listing in data frame)
print(excellent_count)

#Step 4: Visualize
#A: Bar Chart: Avg rating per Category
avg_ratings = df.groupby("Category")["Rating"].mean() #Makes 
plt.bar(avg_ratings.index, avg_ratings.values)
plt.xlabel("Category")
plt.ylabel("Rating")
plt.title("Avg Rating Per Category")
plt.show()

#B: Scatter Plot: Rating vs Year
plt.scatter(df["Rating"], df["Year"], s=20)
plt.ylabel("Rating")
plt.ylabel("Year")
plt.title("Rating/Year")
plt.show()
print(avg_ratings)