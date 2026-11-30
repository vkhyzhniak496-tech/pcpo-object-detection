# Detekcja wybranych obiektów o ustalonym i nieregularnym kształcie (PCPO 2026 — Temat 4)

Projekt realizowany w ramach przedmiotu **Podstawy Cyfrowego Przetwarzania Obrazów**.  
Celem projektu jest opracowanie i implementacja potoku detekcji wybranych obiektów na rzeczywistych obrazach o zróżnicowanych warunkach oświetleniowych (m.in. wielobarwne oświetlenie z dwóch lamp RGB, cienie, złożone tło) z wykorzystaniem klasycznych metod przetwarzania obrazów oraz **autorskiej implementacji Zgeneralizowanej Transformacji Hougha (GHT)**.

---

## 🎯 Założenia i cel projektu

1. **Detekcja wieloetapowa:** Połączenie klasycznego wykrywania prymitywów geometrycznych (odcinki/okręgi) z detekcją obiektów o nieregularnym, ustalonym kształcie za pomocą **Zgeneralizowanej Transformacji Hougha (GHT)** opartej na tablicy *R-table*.
2. **Odporność na trudne oświetlenie:** Przetwarzanie rzeczywistych zdjęć wykonanych w warunkach domowych przy zmiennym oświetleniu z dwóch źródeł RGB (eliminacja artefaktów wynikających z nierównomiernego rozkładu kanałów R, G, B).
3. **Moduł autorski:** Własna implementacja budowy tablicy *R-table* oraz głosowania w przestrzeni akumulatorów $(x_c, y_c)$ (z opcjonalnym uwzględnieniem skali $s$ oraz obrotu $\theta$) w oparciu o kierunek gradientu $\varphi$.

---

## 🏗️ Architektura potoku przetwarzania (Pipeline)

    [Obraz wejściowy RGB]
            │
            ▼
    1. Pre-processing i adaptacja oświetlenia
       (wybór kanału HSV / Lab, odszumianie Gaussa / bilateralne, wyrównanie tła)
            │
            ▼
    2. Ekstrakcja krawędzi i gradientów
       (operator Sobela: moduł G oraz kąt φ = atan2(Gy, Gx), detektor Canny'ego)
            │
            ▼
    3. Detekcja Hougha (Moduł główny)
       ├── Wariant A (Prymitywy): HoughLinesP / HoughCircles + filtracja geometryczna
       └── Wariant B (Autorski GHT): R-table + głosowanie w akumulatorze (xc, yc, θ, s)
            │
            ▼
    4. Post-processing i ewaluacja
       (Non-Maximum Suppression w akumulatorze, rzutowanie obrysu wzorca na oryginał, metryki)

---

## 📁 Struktura repozytorium (może ulec zmianie)

    pcpo-object-detection/
    ├── data/
    │   ├── templates/          # Czyste wzorce obiektów do budowy R-table
    │   ├── raw/                # Surowe zdjęcia testowe (różne warunki oświetlenia RGB)
    │   └── results/            # Wygenerowane obrazy wynikowe i mapy akumulatorów
    ├── src/
    │   ├── preprocessing.py    # Konwersja przestrzeni barw (HSV/Lab), filtracja szumu i oświetlenia
    │   ├── edges.py            # Wyznaczanie krawędzi (Canny) oraz kąta gradientu φ (Sobel)
    │   ├── hough_primitives.py # Detekcja prostych/okręgów + filtracja geometryczna
    │   ├── ght_custom.py       # AUTORSKI MODUŁ: generowanie R-table i głosowanie GHT
    │   └── visualizer.py       # Nakładanie masek/obrysów na czysty obraz wejściowy i wizualizacja
    ├── notebooks/
    │   └── experiments.ipynb   # Brudnopis do strojenia progów i testów na pojedynczych kadrach
    ├── main.py                 # Główny skrypt uruchamiający cały potok przetwarzania
    ├── requirements.txt        # Zależności projektu (opencv-python, numpy, matplotlib)
    └── README.md

---

## 👥 Podział zadań w zespole (Workflow GitHub)

Każdy członek zespołu pracuje na własnym branchu (`feature/nazwa-modulu`) i wystawia Pull Request do `main`.

* **Moduł 1: Zbiór danych i wzorce (`data/`)** — *w realizacji*
  * Zebranie serii 15–20 zdjęć testowych w różnych konfiguracjach oświetlenia (światło dzienne, czerwone/niebieskie/mieszane z lamp RGB, różne kąty i tła).
  * Przygotowanie czystych wzorców (masek konturowych) dla wybranych obiektów.
* **Moduł 2: Pre-processing i krawędzie (`src/preprocessing.py`, `src/edges.py`)**
  * Dobór przestrzeni barw (kanały V/S z HSV lub L z Lab) odpornej na silne zabarwienie światła RGB.
  * Implementacja odszumiania (filtr Gaussa / bilateralny) i wyznaczanie mapy krawędzi oraz macierzy kątów gradientu $\varphi$.
* **Moduł 3: Autorski silnik GHT (`src/ght_custom.py`)** — *w realizacji*
  * Implementacja funkcji `build_r_table(template_edges, gradient_angles, ref_point)` zapisującej wektory $(r, \alpha)$ indeksowane skwantowanym kątem $\varphi$.
  * Implementacja głosowania w tablicy akumulatorów i wyszukiwania maksimów lokalnych (NMS).
* **Moduł 4: Wizualizacja, testy i sprawozdanie (`src/visualizer.py`, `main.py`)**
  * Rysowanie obrysu dopasowanego wzorca oraz mapy cieplnej akumulatora.
  * Porównanie skuteczności detekcji: surowy obraz `GRAY + Canny` vs pełny potok z adaptacją oświetlenia i filtracją.

---

## 🚀 Szybki start

### 1. Klonowanie repozytorium i instalacja zależności

    git clone <URL_REPOZYTORIUM>
    cd pcpo-object-detection
    python -m venv .venv
    source venv/bin/activate  # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

---

## 📋 Kamienie milowe (Checklista)

- [ ] Wybór finalnego zestawu obiektów testowych i wykonanie serii zdjęć w pokoju (różne warianty oświetlenia RGB).
- [ ] Działający pre-processing eliminujący wpływ kolorowego światła i szumu tła.
- [ ] Działająca autorska tablica *R-table* i głosowanie GHT dla translacji $(x_c, y_c)$.
- [ ] Rozszerzenie głosowania o rotację $\theta$ i skalę $s$ (opcjonalnie / dla wybranych kadrów).
- [ ] Zestawienie wyników ilościowych (liczba poprawnych detekcji vs False Positives) do sprawozdania końcowego.