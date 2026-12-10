import requests
import zipfile

URL = "https://s3.amazonaws.com/tripdata/202401-citibike-tripdata.zip"
PLIK = "202401.zip"

print("Pobieram (ok. 370 MB), to może potrwać kilka minut...")
with requests.get(URL, stream=True, timeout=300) as odpowiedz:
    odpowiedz.raise_for_status()
    with open(PLIK, "wb") as f:
        for kawalek in odpowiedz.iter_content(chunk_size=1024 * 1024):
            f.write(kawalek)

paczka = zipfile.ZipFile(PLIK)
print("Zawartość paczki:")
for info in paczka.infolist()[:20]:
    print(info.filename, round(info.file_size / 1024 / 1024, 1), "MB")