import pandas as pd

df = pd.read_csv('data.csv')
print(df)
print("\n")

print("====================")
print("Mengambil 5 data teratas:")
df.head()
print(df.head())
print("\n")

print("====================")
print("Mengambil kolom Produk:")
df["Produk"]
print(df["Produk"])
print("\n")

print("====================")
print("Menghitung Statistik:")
df.describe()
print(df.describe())
print("\n")

print("====================")
print("Membersihkan data:")
df = df.dropna()
print(df)
print("\n")