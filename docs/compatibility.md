# Macierz zgodności

| Środowisko | Cel | Status |
| --- | --- | --- |
| Python | 3.11+ deklarowane; CPython 3.11.18 | PASS na poprzednim SHA |
| Windows | klient / testy jednostkowe | NOT_RUN |
| Linux | Ubuntu GitHub-hosted, testy źródła i wheel | PASS na poprzednim SHA |
| Dane obrazowe / video | rzeczywista instalacja | NOT_RUN |
| Integracja sprzętowa | wskazany host i urządzenie | NOT_RUN |

Nie wolno domniemywać kompatybilności z konkretnym SDK, kodem urządzenia ani profilem sprzętowym na podstawie zielonego CI szkieletu.

Dowód historyczny kandydata: [CI 48409526591](https://github.com/MatPomGit/lib-vis/actions/runs/48409526591), SHA `466b68c5dc7e51587754c246ac61fbebde38c7bd`. 73 testy źródła i 12 testów wheel. Po naprawach wymagany nowy wynik exact-SHA; Windows i pozostałe wersje Python nadal NOT_RUN.
