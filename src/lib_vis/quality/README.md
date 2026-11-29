# quality

Ocena jakości klatki i strumienia.

Rozmycie, ekspozycja, kompletność klatek, jawne progi pomiarowe.

Każdy rekord powinien przenosić jawny identyfikator źródła, czas i status, gdy dotyczą danej operacji. Nie zakładać dostępności sprzętu ani usług na podstawie dokumentacji. Interfejs ma deklarować błędy, timeout i zasady retencji danych.

**Status: PARTIAL.** `measure_quality` oblicza udział poprawnych próbek, minimum, maksimum i średnią; analiza rozmycia i ekspozycji planowana. [Kontrakt](../../../docs/contracts.md) · [Testy](../../../docs/testing.md).
