import pandas as pd
df = pd.read_excel("film_data.xlsx")

df2 = df.sort_values(["year", "imdb"]).copy()
df2 = df2.reset_index(drop=True)

print(df2)
