# Hasil Eksplorasi

## Dimensi 1

- Jumlah data ada 101 data
- Jumlah kolom ada 12 kolom
- 12 Kolom antara lain beserta tipe nya:

IMBD title ID         str
Original titlÊ        str 
Release year          str
Genrë¨                str
Duration              str
Country               str
Content Rating        str
Director              str
Unnamed: 8        float64
Income                str
Votes                str
Score                 str

yang perlu catatan:
- Original titlÊ, perlu perbaikan jadi "Original title", tipe string sudah sesuai
- Realese year, tidak ada typo di nama kolom, isi datanya seperti "1995-02-10" sudah sesuai string type, meski pun namanya kesannya ga sesuai, "Realese year", lebih cocok "Realese date"
- Genrë¨, perlu diubah jadi "Genre", isinya bisa "Action, Crime, Drama", atau "Drama" saja, isi genre bisa lebih dari 1 genre, tipe string sudah sesuai
- Duration, isinya durasi berapa lama film nya, type string kurang sesuai, lebih sesuai integer
- Country, isinya nama negara, tipe string sudah sesuai
- Content Rating, seperti R, PG-13, sudah sesuai tipe string
- Director, nama sutradara seperti "Christopher Nolan", tipe string sudah sesuai
- Unnamed: 8 berasal dari kolom kosong diantara dua titik koma ";;", isinya NaN dari awal baris data sampai akhir
- Income, pendapatan dari penayangan film, sekarang string, padahal nilai yang disimpan seperti,   $ 28815245  ,  $ 24612097, bisa simpan angka dan tambah satu kolom baru "Currency" jika itu dolar atau rupiah. ada data kotor seperti " $ 4o8,035,783", dengan format berbeda dengan koma dan ada huruf "o", mungkin maksudnya 0, harus diperbaiki
- Votes, jumlah vote untuk film tersebut, sekarang str, bagusnya int juga karena angka
- Score, 9.2, 9.4, bagusnya float, untuk menyimpan score film,
- IMBD title ID itu typo, harusnya IMDB title ID

## Dimensi 2

saat run :
print(df.isna().sum())

hasil: 

[20 rows x 12 columns]
IMBD title ID       1
Original titlÊ      1
Release year        1
Genrë¨              1
Duration            2
Country             1
Content Rating     24
Director            1
Unnamed: 8        101
Income              1
Votes               1
Score               1
dtype: int64

pada row baris yang IMDB title id nya NaN, seluruh kolom pada row tersebut juga NaN:
13 NaN NaN NaN NaN NaN ... NaN NaN NaN NaN NaN

terdapat 24 content rating yang NaN, dirty null

ada 101 Unnamed: 8 yang NaN, ini ga penting ga tau juga ini aslinya kolom apaan

sisanya semua ada yang null 1, karena dari satu row yang null semua 

presentase null per kolom:

IMBD title ID       0.99
Original titlÊ      0.99
Release year        0.99
Genrë¨              0.99
Duration            1.98
Country             0.99
Content Rating     23.76
Director            0.99
Unnamed: 8        100.00
Income              0.99
 Votes              0.99
Score               0.99
dtype: float64

unnamed itu null dirty satu kolom semua,

satu baris yang null semua itu juga dirty, 

duration null itu null dirty yang harus dikasih flag, atau mungkin bisa difill dengan nilai durasi rata rata, atau cari sendiri di internet untuk isi sendiri secara manual

   IMBD title ID Original titlÊ Release year          Genrë¨ Duration Country Content Rating                         Director  Unnamed: 8       Income     Votes   Score
13           NaN            NaN          NaN             NaN      NaN     NaN            NaN                              NaN         NaN          NaN        NaN    NaN
14     tt0133093     The Matrix   1999-05-07  Action, Sci-Fi      NaN     USA              R  Lana Wachowski, Lilly Wachowski         NaN  $ 465718588  1.632.315  ++8.7

print(df[df["Genrë¨"] == "Action, Sci-Fi"])

   IMBD title ID              Original titlÊ Release year          Genrë¨ Duration Country Content Rating                         Director  Unnamed: 8       Income     Votes   Score
14     tt0133093                  The Matrix   1999-05-07  Action, Sci-Fi      NaN     USA              R  Lana Wachowski, Lilly Wachowski         NaN  $ 465718588  1.632.315  ++8.7
37     tt0103064  Terminator 2: Judgment Day   1991-12-19  Action, Sci-Fi      137     USA              R                    James Cameron         NaN  $ 520884847    974.970    8.4

content rating null itu dirty null, karena itu harusnya ada karena itu batasan umur

## Dimensi 3

Konsistensi nilai 

### Konsistensi penulisan nilai tiap kolom

for column in columns:
    print("\nKolom:",column)
    
    print(df[column].value_counts(sort=True, ascending=True))

Kolom: IMBD title ID
IMBD title ID
tt0111161    1
tt0068646    1
tt0468569    1
tt0071562    1
tt0110912    1
            ..
tt0070735    1
tt0082096    1
tt0059578    1
tt1832382    1
tt0045152    1
Name: count, Length: 100, dtype: int64

Kolom: Original titlÊ
Original titlÊ
The Shawshank Redemption       1
The Godfather                  1
The Dark Knight                1
The Godfather: Part II         1
Pulp Fiction                   1
                              ..
The Sting                      1
Das Boot                       1
Per qualche dollaro in piÃ¹    1
Jodaeiye Nader az Simin        1
Singin' in the Rain            1
Name: count, Length: 100, dtype: int64

Kolom: Release year
Release year
1995-02-10      1
09 21 1972      1
 23 -07-2008    1
1975-09-25      1
1994-10-28      1
               ..
1982-03-18      1
1965-12-20      1
2011-10-21      1
1953-02-05      1
2000-05-19      2
Name: count, Length: 99, dtype: int64

Kolom: Genrë¨
Genrë¨
Biography, Crime, Drama          1
Adventure, Drama, Sci-Fi         1
Crime, Drama, Mystery            1
Crime, Drama, Fantasy            1
Comedy, Drama, Romance           1
Comedy, Drama, Thriller          1
Drama, Family, Fantasy           1
Drama, Mystery, Sci-Fi           1
Adventure, Comedy, Sci-Fi        1
Crime, Mystery, Thriller         1
Animation, Adventure, Drama      1
Biography, Comedy, Drama         1
Biography, Drama, Music          1
Drama, Music                     1
Horror, Mystery, Thriller        1
Drama, Romance, War              1
Animation, Drama, War            1
Comedy, Drama, Family            1
Drama, Western                   1
Drama, Horror                    1
Horror, Sci-Fi                   1
Drama, Mystery, War              1
Action, Drama, Mystery           1
Comedy                           1
Drama, Mystery, Thriller         1
Animation, Action, Adventure     1
Comedy, Drama                    1
Animation, Adventure, Fantasy    1
Comedy, Drama, War               1
Drama, Film-Noir                 1
Adventure, Drama, War            1
Drama, Romance, Sci-Fi           1
Comedy, Crime                    1
Crime, Drama, Sci-Fi             1
Comedy, Romance                  1
Adventure, Sci-Fi                1
Drama, Mystery                   1
Mystery, Romance, Thriller       1
Adventure, Mystery, Thriller     1
Adventure, Biography, Drama      1
Comedy, Crime, Drama             1
Adventure, Drama, Thriller       1
Comedy, Musical, Romance         1
Action, Crime, Drama             2
Drama, Romance                   2
Action, Sci-Fi                   2
Action, Adventure                2
Mystery, Thriller                2
Animation, Adventure, Comedy     2
Biography, Drama, History        3
Action, Adventure, Sci-Fi        3
Western                          3
Action, Adventure, Fantasy       3
Drama, War                       3
Animation, Adventure, Family     3
Crime, Drama, Thriller           4
Action, Adventure, Drama         6
Crime, Drama                     8
Drama                            9
Name: count, dtype: int64

Kolom: Duration
Duration
175    1
152    1
220    1
       1
201    1
      ..
116    3
119    3
137    3
122    3
149    3
Name: count, Length: 71, dtype: int64

Kolom: Country
Country
US               1
New Zealand      1
New Zesland      1
New Zeland       1
US.              1
Brazil           1
Italy1           1
India            1
Denmark          1
West Germany     1
Iran             1
South Korea      2
Germany          2
France           3
Italy            4
Japan            4
UK              12
USA             62
Name: count, dtype: int64

Kolom: Content Rating
Content Rating
Not Rated     1
Approved      1
Unrated       1
G             6
PG           11
PG-13        12
R            45
Name: count, dtype: int64

Kolom: Director
Director
Sidney Lumet                       1
Lana Wachowski, Lilly Wachowski    1
Irvin Kershner                     1
Jonathan Demme                     1
George Lucas                       1
                                  ..
Quentin Tarantino                  4
Sergio Leone                       4
Alfred Hitchcock                   4
Stanley Kubrick                    5
Christopher Nolan                  6
Name: count, Length: 64, dtype: int64

Kolom: Unnamed: 8
Series([], Name: count, dtype: int64)

Kolom: Income
Income
$ 28815245       1
$ 246120974      1
$ 1005455211     1
$ 4o8,035,783    1
$ 222831817      1
                ..
$ 156000000      1
$ 11487676       1
$ 15000000       1
$ 22926076       1
$ 1864182        1
Name: count, Length: 100, dtype: int64

Kolom:  Votes 
 Votes 
2.278.845    1
1.572.674    1
2.241.615    1
1.098.714    1
1.780.147    1
            ..
236.285      1
226.427      1
226.039      1
214.165      1
213.152      1
Name: count, Length: 100, dtype: int64

Kolom: Score
Score
9.3        1
9.2        1
9.         1
9,.0       1
8,9f       1
08.9       1
8..8       1
8:8        1
++8.7      1
8.7.       1
8,7e-0     1
8,6        1
8.9        2
8.7        2
8.8        3
7.4        3
7.7        4
7.6        4
7.9        5
8.5        6
8.0        6
7.8        6
7.5        6
8.4        7
8.1        7
8.3        8
8.2        8
8.6       11
Name: count, dtype: int64


yang tidak konsisten: Realese year masih ada berbagai macam format
Release year
1995-02-10      1
09 21 1972      1
 23 -07-2008    1
1975-09-25      1
1994-10-28      1

bagusnya disamakan semuan jadi yyyy-MM-dd

duration ada yang null

Country ada tidak konsisten: (US, US., USA, Italy, Italy1, New Zealand, Zesland, Zeland)

Formatting income tidak konsisten:

$ 1005455211     1
$ 4o8,035,783    1
$ 222831817      1

score juga tidak konsisten:

9.3        1
9.2        1
9.         1
9,.0       1
8,9f       1
08.9       1
8..8       1
8:8        1
++8.7      1
8.7.       1
8,7e-0     1

## Dimesi 4
## Validitas data

## jika numeric pakai .describe(), jika str pakai .value_counts() 

## tapi ini kebanyakan sudah kita lakukan berbarengan dengan dimensi 3, jika ingin pakai discribe() kita harus ubah ke int dulu dari str

## tapi kita bisa lakukan ini untuk release year:

df['release_parsed'] = pd.to_datetime(df['Release year'], errors="coerce")

print(df[df['release_parsed'].isna()][['IMBD title ID', 'Release year', 'release_parsed']])

IMBD title ID                 Release year release_parsed
1      tt0068646                   09 21 1972            NaT
2      tt0468569                  23 -07-2008            NaT
5      tt0167260                    22 Feb 04            NaT
9      tt0137523                     10-29-99            NaT
12     tt0060196       23rd December of 1966             NaT
13           NaN                          NaN            NaT
15     tt0167261                     01/16-03            NaT
18     tt0073486                   18/11/1976            NaT
45     tt0034583                     21-11-46            NaT
70     tt0043014  The 6th of marzo, year 1951            NaT
83     tt0086250                   1984-02-34            NaT
84     tt0075314                   1976-13-24            NaT

# Dimensi 5

tidak applicable karena ini single tabel datasets