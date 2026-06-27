import pandas as pd

# Dimensi 1

df = pd.read_csv('data/messy_IMDB_dataset.csv', 
                 encoding='ISO-8859-1',
                 sep=';',
                 on_bad_lines='skip')

columns = df.columns

print(df.shape)
print(df.dtypes)
print(columns)
print(df.head(20))

# Dimensi 2

print(df.isna().sum())

print(df[df['Content Rating'].isna()])

print((df.isna().sum() / len(df) * 100).round(2))

null_duration = df[df['Duration'].isna()]

print(null_duration)
print(df[df["Genrë¨"] == "Action, Sci-Fi"])

# Dimensi 3

## Konsistensi penulisan nilai tiap kolom

for column in columns:
    print("\nKolom:",column)
    
    print(df[column].value_counts(sort=True, ascending=True))
    
# Dimensi 4

## Validitas data

## jika numeric pakai .describe(), jika str pakai .value_counts() 

## tapi ini kebanyakan sudah kita lakukan berbarengan dengan dimensi 3, jika ingin pakai discribe() kita harus ubah ke int dulu dari str

## untuk Release year

df['release_parsed'] = pd.to_datetime(df['Release year'], errors="coerce")

print(df[df['release_parsed'].isna()])

### khusus untuk nge cek tiap kolom manual


print(df[" Votes "].value_counts())

pd.set_option('display.max_rows', None)
print(df['Duration'].value_counts())