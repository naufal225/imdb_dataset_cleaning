## 26-06-2026 — Latihan Mandiri — IMDB Dataset Cleaning
# Ringkasan Temuan dan Keputusan Untuk Setiap Masalah Di Tiap Kolom

## IMBD Title ID

harus nya IMDB Title ID, ada typo penulisan yang harus diperbaiki

## Original titlÊ

Original titlÊ nama kolom nya ubah jadi Original Title, untuk data tidak ada masalah

## Realese year

Realese year terdapat beberapa nilai yang NaT, maka kita perlu menambahkan kolom baru release_year_valid yang menyimpan nilai boolen True/False untuk menandai mana saja yang valid atau tidak, tidak didrop karena masih terdapat data yang berguna untuk dianalisis

## Genrë¨

Genrë¨ ubah nama kolom jadi Genre

## Duration

terdapat 178c, Inf, Not Applicable, untuk 178c, bisa diubah jadi 178 saja nanti," ", -, Inf, Not Applicable, bisa kita lakukan hal yang sama seperti release year, bisa juga kita isi rata rata, bisa juga cari manual data di internet untuk durasi film tersebut.

kenapa pilih solusi ini? data ini hanya 100 baris, dan jumlah film yang duration data nya tidak jelas hanya 2 sampai 4 data, maka cara cari diinternet untuk melengkapi data bisa diandalkan, lebih akurat dibanding ambil rata rata durasi film lainnya

220               1
                  1
201               1
Nan               1
96                1
148               1
Inf               1
178c              1
161               1
179               1
Not Applicable    1
-                 1

## Country

Country ada tidak konsisten: (US, US., USA, Italy, Italy1, New Zealand, Zesland, Zeland)

Country
USA             62
UK              12
Italy            4
Japan            4
France           3
South Korea      2
Germany          2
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
Name: count, dtype: int64

USA, US., US, harus diseragamkan jadi USA, Italy dan Itlay1, diseragamkan jadi Italy, New Zealand, New Zesland, New Zeland, diseragamkan jadi New Zealand, West Germany dan Germany diseragamkan jadi Germany

## Content Rating

~Content rating ada 24 data yang null, kita isi dengan "Not Filled" untuk menandai ini dari awal tidak terisi~

koreksi: keputusan ini tidak tepat karena sama saja dengan membuat kategori baru, solusi yang tepat adalah membuat kolom baru content_rating_missing yang berisi nilai boolean True False

## Unnamed: 8

kolom ini tidak tau maknannya apa, isinya juga tidak ada, bisa dihapus saja

## Income

income, susah karena ada kombinasi koma dan huruf o yang menggantikan angka 0, meski bisa diakali kalau pakai cara saya sendiri, karena ini str, maka dipecah jadi array, dan dilakukan perulangan untuk ambil satu persatu angka dari depan masukkan ke variabel baru dan o ubah jadi 0, dan buat titik koma dan karakter ga kepake lainnya, reverse string hasilnya dan jadikan int

jadi keputusannya di clean untuk jadi karakter numerik, karena kolom ini harus nya numerik bukan string, nilai kotor nya diperbaiki bukan diflag karena terdapat data bisnis yang berguna

## Score

score juga bisa dengan cara yang sama, namun kita pakai titik sebagai pengganti koma karena bisa saja score nya nilainya memang float seperti 9.8

diseragamkan semua dengan format float number

## Votes

ubah tipe kolom dan nilai semua jadi integer, kolom ini harus nya integer dan ubah jadi integer dapat mempermudah analisis bisnis berikutnya

perlu cleaning untuk hapus separator, ubah jadi integer

 Votes 
2.278.845    1
1.572.674    1
2.241.615    1
1.098.714    1
1.780.147    1
1.604.280    1
1.183.248    1
668.473      1
2.002.816    1
1.807.440    1
1.755.490    1
1.619.920    1
672.499      1
1.632.315    1
1.449.778    1
1.132.073    1
991.505      1
891.071      1
1.449.256    1
1.402.015    1
1.234.134    1
1.204.107    1
1.203.825    1
1.112.336    1
685.856      1
626.693      1
605.648      1
470.931      1
388.310      1
307.958      1
1.308.193    1
1.159.703    1
1.155.723    1
1.027.330    1
1.014.218    1
1.007.598    1
974.970      1
968.947      1
917.248      1
855.097      1
736.691      1
707.942      1
690.732      1
586.765      1
509.953      1
295.220      1
225.438      1
223.050      1
211.250      1
1.480.582    1
1.317.856    1
1.098.879    1
974.734      1
869.480      1
865.510      1
796.486      1
768.874      1
754.786      1
591.251      1
501.082      1
441.115      1
432.390      1
352.455      1
349.642      1
335.892      1
332.217      1
331.045      1
302.317      1
197.381      1
195.789      1
1.229.958    1
1.049.009    1
941.683      1
928.036      1
896.551      1
889.875      1
864.461      1
837.379      1
766.589      1
748.291      1
740.301      1
739.717      1
721.343      1
703.264      1
690.480      1
658.175      1
639.500      1
587.866      1
389.322      1
362.897      1
361.028      1
352.786      1
291.628      1
269.616      1
261.504      1
236.285      1
226.427      1
226.039      1
214.165      1
213.152      1

### ada 1 baris ada yang null semua, makannya semua kolom ada null minimal 1, itu tidak ada makna bisnis apa apa, bisa dihapus juga


## Langkah-Langkah Cleaning

1. Hapus baris yang isinya null [v]
2. Hapus kolom Unnamed: 8 [v]
3. Rename kolom yang penamaannya typo/encoding nya rusak [v]
4. Handle null (Duration, Content Rating) [v]
5. Standarisasi Dan Normalisasi (Country [v], Release year [v], Income [v], Score [v], Votes [v])
6. Type Casting (str -> int, Income, Score, Votes, Duration) [v]