# Roadmap lib-vis

| Etap | Przedmiot | Stan |
| --- | --- | --- |
| V0 | Struktura Computer Vision i kontrakty | IN_PROGRESS |
| V1 | Model Frame i operacje formats/transforms | IN_PROGRESS |
| V2 | Kalibracja i geometria | IN_PROGRESS |
| V3 | Cechy, detekcja i segmentacja | NOT_STARTED |
| V4 | Adapter strumienia, jakość i synchronizacja | IN_PROGRESS |
| V5 | Testy rzeczywistych obrazów i integracja z lib-track | NOT_STARTED |

Wszystkie moduły są rozwojowe. Śledzenie międzyklatkowe i zarządzanie tożsamością pozostają w `lib-track`. Wydanie, wdrożenie Pages i testy sprzętowe wymagają odrębnej kontroli.

## Najbliższe pakiety prac

**Wersja planu:** 1.0.0 · **Data:** 2026-12-03 · **Priorytet:** P1 (kolejny etap po P0)
**Szacunek:** 2–3 PR do odbioru zaplanowanego zakresu. To liczba pakietów pracy, nie procent gotowości ani gwarancja wydania.

### Punkt wyjścia

0.2.0: przeniesione operacje RGB, głębi i LWIR, jakość, parowanie i model kamery. Brak potwierdzonego konsumenta w `docs/consumers.md`.

Wersja źródłowa zapisana w metadanych: `0.2.0`.

Źródła: [main e86f5dbb01](https://github.com/MatPomGit/lib-vis/commit/e86f5dbb0127a62d1666fadaacd6e6241358c391) · [README](https://github.com/MatPomGit/lib-vis/blob/e86f5dbb0127a62d1666fadaacd6e6241358c391/README.md) · [PROJECT_STATE.yaml](https://github.com/MatPomGit/lib-vis/blob/e86f5dbb0127a62d1666fadaacd6e6241358c391/PROJECT_STATE.yaml) · [kod](https://github.com/MatPomGit/lib-vis/blob/e86f5dbb0127a62d1666fadaacd6e6241358c391/src/lib_vis/__init__.py).

### Kolejność realizacji

1. **Pierwsze zadanie.** Porównać sześć publicznych symboli i wyniki z `lib-prct` na tych samych uprawnionych fixture. Zweryfikować jednostki, osiową głębię Z, niezgodne domeny zegarowe i granicę tolerancji.
2. **Weryfikacja.** Uruchomić czystą instalację i jeden przepływ offline u odbiorcy: załadowanie ramek, pomiar jakości, parowanie i projekcja z jawną kalibracją. Przypiąć SHA.
3. **Odbiór i dalszy zakres.** Dopiero po tym rozważyć jeden rzeczywisty adapter akwizycji. Nie przenosić identyfikacji ścieżek z `lib-track` ani ogólnej korekcji dryfu z `lib-sync`.

### Kryterium zamknięcia

Pakiet albo minimalny przepływ offline zweryfikowany poza checkoutem, udokumentowane testy na docelowym SHA i jeden opisany przypadek użycia. Walidacja urządzenia wyłącznie tam, gdzie jest wymagana przez zakres. Stabilne wydanie wymaga dodatkowo niezależnej recenzji, licencji, zgodności kontraktu, autoryzacji oraz testu instalacji wydanego artefaktu.
