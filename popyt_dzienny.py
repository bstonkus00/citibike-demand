import os
import zipfile
import pandas as pd

PLIK = "202401.zip"
paczka = zipfile.ZipFile(PLIK)
pliki_csv = [n for n in paczka.namelist() if n.endswith(".csv")]

dni = pd.Series(dtype="float64")
liczba_wierszy = 0

for nazwa in pliki_csv:
    # najpierw tylko nagłówek, żeby zobaczyć nazwy kolumn
    with paczka.open(nazwa) as plik:
        kolumny = pd.read_csv(plik, nrows=0).columns.tolist()
    print(nazwa, "-> kolumny:", kolumny)

    if "started_at" not in kolumny:
        print("Nie ma kolumny started_at, przerywam.")
        raise SystemExit

    # potem czytamy tylko jedną kolumnę, po 500 tys. wierszy naraz
    with paczka.open(nazwa) as plik:
        for kawalek in pd.read_csv(plik, usecols=["started_at"], chunksize=500_000):
            daty = pd.to_datetime(kawalek["started_at"]).dt.date
            dni = dni.add(daty.value_counts(), fill_value=0)
            liczba_wierszy += len(kawalek)

wynik = (dni.sort_index().astype(int)
            .rename("przejazdy").rename_axis("data").reset_index())

print(wynik)
print("Razem przejazdów:", liczba_wierszy)

os.makedirs("dane", exist_ok=True)
wynik.to_parquet("dane/popyt_dzienny_202401.parquet", index=False)
print("Zapisano: dane/popyt_dzienny_202401.parquet")
