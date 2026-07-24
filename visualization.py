import pandas as pd
import matplotlib.pyplot as plt

# Read dataset
df = pd.read_csv("books_data.csv")

# Count ratings
rating_counts = df["Rating"].value_counts()

# Create bar chart
plt.figure(figsize=(8,5))
plt.bar(rating_counts.index, rating_counts.values)

plt.title("Book Ratings")
plt.xlabel("Rating")
plt.ylabel("Number of Books")

plt.savefig("book_ratings_chart.png")
plt.show()