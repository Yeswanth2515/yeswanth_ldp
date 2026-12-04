
import re
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt



df = pd.read_csv("customer_reviews.csv")

print("Dataset:")
print(df.head())

print("\nSentiment distribution:")
print(df["Sentiment"].value_counts())



def preprocess_review(review):
    review = review.lower()
    review = re.sub(r"[^\w\s]", "", review)
    return review


df["Cleaned_Review"] = df["Review"].apply(preprocess_review)



df["Word_Count"] = df["Cleaned_Review"].apply(
    lambda review: len(review.split())
)

filtered_df = df[
    df["Sentiment"].str.lower().isin(["positive", "negative"])
].copy()

positive_reviews = filtered_df[
    filtered_df["Sentiment"].str.lower() == "positive"
]

negative_reviews = filtered_df[
    filtered_df["Sentiment"].str.lower() == "negative"
]

positive_average = np.mean(positive_reviews["Word_Count"])
negative_average = np.mean(negative_reviews["Word_Count"])

print("\nAverage Word Count:")
print(f"Positive reviews: {positive_average:.2f}")
print(f"Negative reviews: {negative_average:.2f}")



plt.figure(figsize=(8, 5))

plt.hist(
    positive_reviews["Word_Count"],
    bins=6,
    alpha=0.6,
    label="Positive",
    color="green"
)

plt.hist(
    negative_reviews["Word_Count"],
    bins=6,
    alpha=0.6,
    label="Negative",
    color="red"
)

plt.xlabel("Word Count")
plt.ylabel("Number of Reviews")
plt.title("Word Count Distribution by Sentiment")
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.show()



sample_positive = positive_reviews.iloc[0]

plt.figure(figsize=(8, 5))

plt.hist(
    positive_reviews["Word_Count"],
    bins=6,
    alpha=0.6,
    color="green",
    label="Positive Reviews"
)

plt.axvline(
    sample_positive["Word_Count"],
    color="blue",
    linestyle="--",
    linewidth=2,
    label="Selected Positive Review"
)

plt.xlabel("Word Count")
plt.ylabel("Number of Reviews")
plt.title("Selected Positive Review vs Positive Review Distribution")
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.show()

print("\nSelected Positive Review:")
print(sample_positive["Review"])
print("Word Count:", sample_positive["Word_Count"])
