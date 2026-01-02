import requests
from bs4 import BeautifulSoup

url = "https://www.interia.pl"
wizytowka = {'User-Agent':'Mozilla/5.0' }

odpowiedz = requests.get(url, headers=wizytowka)

soup = BeautifulSoup(odpowiedz.text, 'html.parser')

tytul = soup.title.text 

print(f"Tytul strony to {tytul}")

print("\n--- GŁÓWNE NAGŁÓWKI Z INTERII ---")

# Szukamy wszystkich tagów h2 (najczęstsze dla tytułów newsów)
naglowki = soup.find_all('h2')

# Zmień tę linię:
naglowki = soup.find_all('a') 

for n in naglowki[:20]: # Sprawdźmy 20 pierwszych linków
    tekst_newsa = n.text.strip()
    if len(tekst_newsa) > 5: 
        print(f"-> {tekst_newsa}")

# Otwieramy plik w trybie 'w' (write - pisanie)
with open("raport.txt", "w", encoding="utf-8") as plik:
    plik.write("--- RAPORT NAGŁÓWKÓW INTERII ---\n")
    
    for n in naglowki:
        tekst = n.text.strip()
        if len(tekst) > 5:
            # Zamiast print, piszemy do pliku
            plik.write(f"- {tekst}\n")

print("Sukces! Sprawdź folder swojego projektu, powinien tam być plik raport.txt")