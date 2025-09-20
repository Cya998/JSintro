import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd  

df = sns.load_dataset("iris")  # loads directly into DataFrame
df.to_csv("iris.csv", index=False)  # save as CSV
print(df.head(7))  # print first 7 rows
print(df.isnull().sum()) # check for missing values
print(df.duplicated().sum()) # check for duplicates
print(df[df.duplicated()]) # print duplicate rows
df.drop_duplicates(inplace=True)   # remove duplicates
print(df.duplicated().sum())  # check again for duplicates

print (df.info())  # print summary info
print (df.describe())  # print statistical summary
print(df.groupby("species").mean()) # mean values by species
print(df["species"].value_counts())  # count of each species
print(df.corr(numeric_only=True))

# Pie chart of species distribution
df["species"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%",   # show percentages
    startangle=90,       # rotate so it looks nicer
    shadow=True,         # adds a drop shadow
    colors=["#d954e8","#6b0964","#102968"] 
)
plt.title("Distribution of Iris Species")
plt.ylabel("")  # removes the 'species' label on y-axis
plt.show()

plt.bar(df["species"], df["sepal_length"], color=["#d954e8","#6b0964","#102968"])
plt.title("Sepal Length by Species")    
plt.xlabel("Species")
plt.ylabel("Sepal Length (cm)")
plt.show()

plt.hist(df["petal_length"], bins=10, color="#6b0964", edgecolor="black")
plt.title("Distribution of Petal Length")   
plt.xlabel("Petal Length (cm)")
plt.ylabel("Frequency") 
plt.show()

plt.scatter(df["sepal_length"], df["sepal_width"], c='pink', alpha=0.5)
plt.title("Sepal Length vs Sepal Width")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Sepal Width (cm)")
plt.show()