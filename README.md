# Detekcja i śledzenie pojazdów na nagraniu wideo za pomocą GHT (PCPO 2026 — Temat 4)

Celem projektu jest opracowanie i implementacja klasycznego potoku detekcji oraz śledzenia samochodów na nagraniu wideo ze statycznej kamery (widok z wiaduktu) z wykorzystaniem filtracji krawędziowej oraz **autorskiej Zgeneralizowanej Transformacji Hougha (GHT)** opartej na tablicy *R-table*.

---

## 🎯 Założenia i cel projektu

1. **Detekcja cech sylwetki pojazdu:** Dobór przestrzeni barw, wygładzania oraz progów detekcji krawędzi tak, aby na mapie krawędzi stabilnie zachować kluczowe elementy bryły samochodu (od linii dachu i słupków przedniej szyby po dolną krawędź zderzaka), minimalizując zbędny szum tła.
2. **Wyodrębnienie właściwego kształtu (Moduł autorski GHT):** Własna implementacja budowy tablicy *R-table* oraz głosowania w przestrzeni akumulatorów $(x_c, y_c, s)$ na podstawie kąta gradientu $\varphi$. Algorytm odsiewa przypadkowe krawędzie sceny (pasy ruchu, strzałki na asfalcie, elementy tunelu/wiaduktu) i pozostawia wyłącznie obiekty zgodne geometrycznie ze wzorcem samochodu.
3. **Wizualizacja na oryginalnym strumieniu wideo:** Rzutowanie zidentyfikowanych pojazdów (prostokąt / obrys wzorca) bezpośrednio na czyste, oryginalne klatki RGB oraz utrzymanie ciągłości detekcji przez kolejne klatki przejazdu.

---

## 🏗️ Architektura potoku przetwarzania (Pipeline)

    [Nagranie wideo .mp4 / Klatka RGB]
            │
            ▼
    1. Pre-processing i bazowa detekcja krawędzi (src/preprocessing.py)
       (konwersja HSV / Lab, adaptacyjne wygładzanie Gaussa, Canny + Sobel: kąt gradientu φ)
            │
            ▼
    2. Autorska Zgeneralizowana Transformacja Hougha (src/ght_custom.py)
       (R-table wzorca samochodu + głosowanie w akumulatorze (xc, yc, s) -> odsianie tła i zostawienie aut)
            │
            ▼
    3. Wizualizacja na oryginale (src/visualisation.py)
       (nałożenie prostokątów/obrysów zidentyfikowanych samochodów na czysty obraz RGB + zapis wideo)

---

## 📁 Struktura repozytorium

    pcpo-object-detection/
    ├── data/
    │   ├── templates/          # maetiriały
    ├── src/
    │   ├── preprocessing.py    # Dobór kanału barw, filtracja szumu, Canny oraz kąt gradientu φ (Sobel) - M
    │   ├── ght_custom.py       # budowa R-table, głosowanie GHT ze skalą s i filtracja maksimów - V
    │   └── visualisation.py    # Rysowanie prostokątów/obrysów wykrytych aut na oryginalnym nagraniu RGB
    ├── notebooks/
    │   └── experiments.ipynb   # Brudnopis do empirycznego strojenia parametrów na wybranych kadrach (śmietnik)
    ├── main.py                 # Główny skrypt spinający cały potok przetwarzania
    ├── requirements.txt        # Zależności projektu (opencv-python, numpy, matplotlib)
    └── README.md

---

## 👥 Podział zadań

Każdy członek zespołu pracuje na własnym branchu (`feature/nazwa-modulu`) i wystawia Pull Request do `main`.

* **Moduł 1 (Zrealizowany — baza danych i podgląd klatek):**
  * Podział nagrania wideo na pojedyncze klatki testowe (`cv2.VideoCapture`) oraz wstępna weryfikacja zachowania filtrów na kadrach z ruchu ulicznego.
* **Moduł 2: Pre-processing i ekstrakcja krawędzi (`src/preprocessing.py`)**
  * Wyznaczenie i zaimplementowanie parametrów filtracji (przestrzeń barw `Lab`/`HSV`, wygładzanie Gaussa, progi Canny'ego oraz kąt gradientu $\varphi = \text{atan2}(G_y, G_x)$) gwarantujących czytelny obrys samochodu (w tym linii zderzaka) gotowy pod głosowanie GHT.
* **Moduł 3: Autorski silnik GHT (`src/ght_custom.py`)**
  * Przygotowanie wzorca sylwetki pojazdu (`data/templates/`) i budowa tablicy *R-table*.
  * Implementacja głosowania w przestrzeni akumulatorów $(x_c, y_c, s)$ oraz selekcja maksimów (NMS), tak aby z mapy krawędzi sceny odseparować wyłącznie samochody.
* **Moduł 4: Wizualizacja i spięcie potoku (`src/visualisation.py`, `main.py`)**
  * Rzutowanie wykrytych pozycji pojazdów na oryginalny obraz RGB (sygnalizacja prostokątem / obrysem) dla kolejnych klatek wideo oraz eksport gotowego pliku wynikowego `.mp4`.

---

## 🚀 Szybki start

### 1. Klonowanie repozytorium i instalacja zależności

    git clone <repo-url>
    cd pcpo-object-detection
    python -m venv .venv
    source .venv/bin/activate  # Windows PowerShell: .\.venv\Scripts\Activate.ps1
    pip install -r requirements.txt



## 📋 Kamienie milowe (Checklista)

- [x] Ekstrakcja klatek z nagrania wideo i wstępne testy filtracji krawędziowej.
- [ ] Zamknięcie parametrów `preprocessing.py` (czytelne cechy auta od zderzaka wzwyż + macierz kątów $\varphi$).
- [ ] Działająca autorska tablica *R-table* i głosowanie GHT w `ght_custom.py` (izolacja samych pojazdów ze sceny).
- [ ] Nałożenie detekcji (prostokątów) na oryginalne nagranie wideo w `visualisation.py` i eksport klipu wynikowego.