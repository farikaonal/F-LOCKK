from flask import Flask, render_template, request
import random

app = Flask(__name__)

# Karakter seti ve özel karakterler
karakter_seti = list("ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ0123456789")
ozel_karakterler = {".": "Q", "!": "Z", "?": "X"}
ters_ozel_karakterler = {v: k for k, v in ozel_karakterler.items()}

# Alfabe karıştırma
def alfabe_karistir(parola):
    random.seed(parola)
    karisik = karakter_seti.copy()
    random.shuffle(karisik)
    return karakter_seti, karisik

def sayi_karistir(parola):
    sayilar = list("0123456789")
    random.seed(parola + "sayi")
    karisik = sayilar.copy()
    random.shuffle(karisik)
    return sayilar, karisik

# Şifreleme / çözme fonksiyonları
def metin_sifrele(metin, parola):
    alfabe, karisik = alfabe_karistir(parola)
    sonuc = ""
    for karakter in metin.upper():
        if karakter in alfabe:
            sonuc += karisik[alfabe.index(karakter)]
        elif karakter in ozel_karakterler:
            sonuc += ozel_karakterler[karakter]
        else:
            sonuc += "?"
    return sonuc

def metin_coz(metin, parola):
    alfabe, karisik = alfabe_karistir(parola)
    sonuc = ""
    for karakter in metin.upper():
        if karakter in karisik:
            sonuc += alfabe[karisik.index(karakter)]
        elif karakter in ters_ozel_karakterler:
            sonuc += ters_ozel_karakterler[karakter]
        else:
            sonuc += "?"
    return sonuc

def sayi_sifrele(metin, parola):
    sayilar, karisik = sayi_karistir(parola)
    return ''.join(karisik[sayilar.index(c)] if c in sayilar else '?' for c in metin)

def sayi_coz(metin, parola):
    sayilar, karisik = sayi_karistir(parola)
    return ''.join(sayilar[karisik.index(c)] if c in karisik else '?' for c in metin)

# Ana sayfa yönlendirmesi
@app.route('/', methods=['GET', 'POST'])
def index():
    sonuc = ""
    if request.method == 'POST':
        veri = request.form['veri']
        parola = request.form['parola']
        secim = request.form['secim']
        islem = request.form['islem']

        if not veri or not parola:
            sonuc = "Lütfen hem metin/sayı hem parola giriniz."
        else:
            if secim == "metin":
                sonuc = metin_sifrele(veri, parola) if islem == "sifrele" else metin_coz(veri, parola)
            elif secim == "sayi":
                sonuc = sayi_sifrele(veri, parola) if islem == "sifrele" else sayi_coz(veri, parola)

    return render_template("index.html", sonuc=sonuc)

if __name__ == '__main__':
    app.run(debug=True)