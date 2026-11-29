# formats

Dekodowanie obrazu i konwersje przestrzeni barw.

MIME, format pikseli, orientacja, rozdzielczość, metadane wejścia/wyjścia.

Każdy rekord powinien przenosić jawny identyfikator źródła, czas i status, gdy dotyczą danej operacji. Nie zakładać dostępności sprzętu ani usług na podstawie dokumentacji. Interfejs ma deklarować błędy, timeout i zasady retencji danych.

**Status: PARTIAL.** Dostępne `Frame` i `Modality` z walidacją RGB, depth i LWIR; dekodowanie i konwersje planowane. [Kontrakt](../../../docs/contracts.md) · [Testy](../../../docs/testing.md).
