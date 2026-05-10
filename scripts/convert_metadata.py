import pandas as pd

df = pd.read_csv("../metadata/new-age-hathi-metadata.txt", sep="\t")
df.to_csv("../metadata/new-age-hathi-metadata.csv", index=False)
