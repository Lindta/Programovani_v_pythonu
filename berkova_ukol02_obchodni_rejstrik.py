# Cast 1
import requests
hledane_ico = input("Zadeje ICO hledaneho subektu: ")
adresa = "https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/" #22834958
adresa_ico = adresa + hledane_ico
print(adresa_ico)
response = requests.get(adresa_ico)
subjekt = response.json()
print(subjekt['obchodniJmeno'])
print(subjekt['sidlo']['textovaAdresa'])

# Cast 2
import requests
hledany_nazev = input("Zadeje nazev nebo cast nazvu hledaneho subektu: ").lower()
headers = {
    "accept": "application/json",
    "Content-Type": "application/json",
}
data = {'obchodniJmeno': hledany_nazev}
response = requests.post("https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/vyhledat", headers=headers, json=data)
shodne_subjekty = response.json()
 
pocet_subjektu = shodne_subjekty['pocetCelkem']
print(f"Nalezeno subjektu: {pocet_subjektu}")

for subjekt in shodne_subjekty['ekonomickeSubjekty']:
    print(subjekt['obchodniJmeno'])
                               

# Bonus
import requests
hledany_nazev = input("Zadeje nazev nebo cast nazvu hledaneho subektu: ").lower()
headers = {
    "accept": "application/json",
    "Content-Type": "application/json",
}

data = {'obchodniJmeno': hledany_nazev}
response = requests.post("https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/vyhledat", headers=headers, json=data)
shodne_subjekty = response.json()



data = {"kodCiselniku": "PravniForma", "zdrojCiselniku": "res"}
response = requests.post("https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ciselniky-nazevniky/vyhledat", headers=headers, json=data)
metadata = response.json()
polozky_ciselniku_pravnich_forem = metadata['ciselniky'][0]['polozkyCiselniku']

def find_legal_form(x, polozky_ciselniku_pravnich_forem = polozky_ciselniku_pravnich_forem):
    for polozka in polozky_ciselniku_pravnich_forem:
        if x == polozka['kod']:
            return polozka['nazev'][0]['nazev']
    return "neexistujici kod"



pocet_subjektu = shodne_subjekty['pocetCelkem']
print(f"Nalezeno subjektu: {pocet_subjektu}")

for subjekt in shodne_subjekty['ekonomickeSubjekty']:
    obchodni_jmeno = subjekt['obchodniJmeno']
    pravni_forma = find_legal_form(subjekt['pravniForma'])
    print(f"{obchodni_jmeno}, {pravni_forma}")
