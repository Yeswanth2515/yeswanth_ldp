
import re
import numpy as np
import pandas as pd



df = pd.read_csv("songs.csv")

print("Total songs loaded:", len(df))



def preprocess_lyrics(lyrics):
    lyrics = str(lyrics).lower()
    lyrics = re.sub(r"[^\w\s]", "", lyrics)
    return lyrics


df["Cleaned_Lyrics"] = df["Lyrics"].apply(preprocess_lyrics)



if len(df) < 10:
    print("Dataset must contain at least 10 songs.")
else:
    random_indices = np.random.choice(
        len(df),
        size=10,
        replace=False
    )

    random_sample = df.iloc[random_indices]

    print("\n--- Randomly Selected 10 Song Lyrics ---")

    for index, (_, row) in enumerate(random_sample.iterrows(), start=1):
        print(f"\nSong {index}:")
        print(row["Cleaned_Lyrics"])
