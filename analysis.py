import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("bestsellers.csv")
print(df.head())
print(df.isna().sum())

books = df.sort_values("Year").drop_duplicates(["Name", "Author"], keep="last")

print(books["Author"].value_counts().head(10))
print(books["Genre"].value_counts())
print(books.groupby("Genre")[["User Rating", "Price"]].mean(),round(2))
print(books.nlargest(10, "Reviews")[["Name", "Author", "Reviews"]])

books["Author"].value_counts().head(10).plot.barh(title="Top authors")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("top_authors.png")