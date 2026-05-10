# Intelligens Tanulási Asszisztens

## 1. Projekt leírása
A projekt egy valós tanulmányi problémára nyújt megoldást: a hosszú tananyag gyors és hatékony feldolgozására. Az alkalmazás egy többlépcsős generatív MI folyamat során összefoglalót készít a megadott szövegekből, majd automatikusan ellenőrző kérdéseket generál belőlük, ezzel segítve a tanulás folyamatát.

## 2. Telepítés és Futtatás
Az alkalmazás futtatásához Python környezet és a szükséges csomagok telepítése szükséges.

**Függőségek telepítése:**
```bash
pip install -r requirements.txt
```
*(A requirements.txt tartalma: `streamlit` és `groq`)*

**Futtatás:**
```bash
streamlit run app.py
```

## 3. Technikai megvalósítás és Architektúra
* **Frontend:** Az alkalmazás felhasználói felülete Streamlit elemekkel készült, biztosítva az interaktivitást és az átláthatóságot.
* **Backend & API:** A feldolgozást a Groq API végzi a nyílt forráskódú *Llama-3.1-8b-instant* modell segítségével.
* **Paraméterezés:** A felületen oldalsáv segítségével dinamikusan állítható a modell kreativitása (`temperature`) és a válasz maximális hossza (`max_tokens`).
* **Hibakezelés:** A kód stabilan kezeli a tipikus felhasználói és rendszerhibákat (üres input, hiányzó API kulcs, API kapcsolódási hibák).

## 4. Prompt Engineering technikák
Az alkalmazás több prompt engineering technikákat is alkalamaz az optimális kimenet eléréséhez:
* **Persona:** Az MI utasítást kap egy karakter felvételére (pl. "precíz egyetemi professzor").
* **Chain-of-Thought:** Az 1. lépésben a modell utasításokat kap (kulcsszavak -> fő üzenet -> szöveg), hogy logikusabban építse fel a választ.
* **Few-shot prompting:** A 2. lépésben a prompt pontos mintákat tartalmaz a kívánt kvíz formátumról.

## 5. Etikai reflexió
A dokumentáció és a fejlesztés során az alábbi etikai kockázatokat vettem figyelembe:
* **Téves tartalom kockázata (Hallucináció):** A nagy nyelvi modellek hajlamosak téves információkat generálni. A projektben a `temperature` paraméter alacsonyan tartásával csökkentjük ennek esélyét, ugyanakkor a felhasználónak tudatában kell lennie, hogy a generált kvízek emberi ellenőrzést igényelhetnek.
* **Adatvédelem:** A beillesztett szövegek külső API-n (Groq) keresztül kerülnek feldolgozásra, így érzékeny személyes vagy védett intézményi adatok beillesztése biztonsági kockázatot jelenthet.
* **Bias (Torzítás) lehetősége:** A tesztkérdések generálásakor a modell támaszkodhat a betanítási adataiban lévő rejtett torzításokra, ezért a rendszer promptok az objektivitásra fókuszálnak.