import pandas as pd
import matplotlib.pyplot as plt

file_path = 'C:\\Users\\Kacper\\Desktop\\Szkoła\\Semestr6\\PPY\\LAB5\\ppylab\\imdb_top_1000.csv'
df = pd.read_csv(file_path)

df['Gross'] = df['Gross'].str.replace(',', '').astype(float)

pd.options.display.float_format = '{:.2f}'.format

mean_gross_by_genre = df.groupby('Genre')['Gross'].mean().sort_values(ascending=False)

q3 = df['Gross'].quantile(0.75)
filtered_mean_gross_by_genre = mean_gross_by_genre[mean_gross_by_genre > q3]

plt.figure(figsize=(12, 6))

filtered_mean_gross_by_genre.plot(kind='bar', color='skyblue')

plt.title('Średnie zarobki filmów według gatunku')
plt.xlabel('Gatunek filmu')
plt.ylabel('Średnie zarobki w $')

plt.xticks(rotation=45, fontsize=8, ha='right')

plt.ticklabel_format(axis='y', style='plain')
plt.ylim(min(filtered_mean_gross_by_genre) * 0.9, max(filtered_mean_gross_by_genre) * 1.1)

plt.grid(axis='y')
plt.tight_layout()

plt.show()