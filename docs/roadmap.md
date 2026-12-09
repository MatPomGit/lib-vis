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

**Wersja planu:** 1.1.0 · **Data:** 2026-12-03 · **Priorytet:** P0 (odbiór istniejącej integracji)

### Stan i dowody

`app-robo-perception` importuje `Frame`, `measure_quality` i `pair_frames` na pinie `30e2273f36b7e0f0be439af742d45fc54a7bc4a4`. Ten sam pin występuje w zestawie ARC-Robo, którego test offline na ramkach syntetycznych przeszedł. Nie potwierdza to walidacji fizycznej.

### Następny pakiet prac

Utrwalić pin i test odbiorcy dla jakości i parowania. Porównanie semantyki z `lib-prct` wykonywać w zakresie migracji, nie jako warunek ponownego odkrywania istniejącego konsumenta.

### Kryterium odbioru

Zapisać dokładne rewizje, polecenie i zakres faktycznie wykonanego testu. Walidacja sprzętu, zgoda na badanie i wydanie pozostają odrębnymi bramkami, jeśli dotyczą zadania.

## Pakiet stabilizacyjny 0.2.1 (2026-12-09)

Zakres: regresja kontraktu API i syntetycznego interfejsu odbiorcy, build sdist/wheel i clean install. Warunek odbioru: zielone kontrole exact-SHA, niezależna recenzja R2; test rzeczywistych scenariuszy offline przypiętej aplikacji z kandydatem w CI stanowi odrębny dowód. Bez zmian pinów odbiorców, release, sprzętu i Pages.

Naprawy E4: SPDX/PEP 639, przypięte narzędzia budowania, akcje Node 24, test rzeczywistego odbiorcy i zgodność metadanych. Wynik wymaga CI nowego HEAD; poprzedni dowód: [48409526591](https://github.com/MatPomGit/lib-vis/actions/runs/48409526591).
