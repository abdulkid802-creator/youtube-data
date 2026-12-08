import pandas as pd

raw_df = pd.read_csv("Trending videos on youtube dataset.csv")
print(raw_df.head())
print(raw_df.columns)
print(raw_df.shape)
print(raw_df.info())