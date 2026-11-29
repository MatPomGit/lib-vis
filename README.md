# lib-vis

**Computer vision:** biblioteka akwizycji, przetwarzania i analizy obrazów oraz strumieni wideo, obejmująca także detekcję, segmentację i geometrię komputerowego widzenia.

**Status: DEVELOPMENT / NOT_RELEASED.** Dostępne są referencyjne operacje RGB, głębi i LWIR, przeniesione z lib-prct.

## Moduły

| Moduł | Zakres | Status |
| --- | --- | --- |
| [capture](src/lib_vis/capture/README.md) | Źródła obrazów, sekwencje i strumienie wideo | PLANNED |
| [formats](src/lib_vis/formats/README.md) | Dekodowanie i konwersje formatów obrazu | IMPLEMENTED (reference) |
| [transforms](src/lib_vis/transforms/README.md) | Skalowanie, kadrowanie, normalizacja i przekształcenia | PLANNED |
| [calibration](src/lib_vis/calibration/README.md) | Parametry kamer, dystorsja, geometria projekcji | IMPLEMENTED (reference) |
| [features](src/lib_vis/features/README.md) | Cechy i punkty kluczowe obrazu | PLANNED |
| [detection](src/lib_vis/detection/README.md) | Detekcja obiektów i pozycji w pojedynczej klatce | PLANNED |
| [segmentation](src/lib_vis/segmentation/README.md) | Segmentacja semantyczna lub instancyjna jednej klatki | PLANNED |
| [geometry](src/lib_vis/geometry/README.md) | Geometria 2D/3D, głębia i przepływ optyczny | PLANNED |
| [quality](src/lib_vis/quality/README.md) | Jakość obrazu, artefakty i kompletność | IMPLEMENTED (reference) |
| [sync](src/lib_vis/sync/README.md) | Znaczniki czasu, kolejność i buforowanie | IMPLEMENTED (reference) |

`lib-vis` odpowiada za obserwacje obrazu w pojedynczych klatkach i pomiary geometryczne. **Wieloobiektowy tracking, identyfikatory ścieżek, ich kojarzenie i historię ruchu utrzymuje `lib-track`.** Inferencję językowo-wizualną i modele multimodalne obsługuje `lib-vlm`; `lib-sig` odpowiada za ogólne DSP; prywatne `devices` zawiera kontrakty aparatury.

[Architektura](ARCHITECTURE.md) · [Kontrakt API](docs/contracts.md) · [Plan testów](docs/testing.md) · [Roadmap](docs/roadmap.md).

Instalacja lokalna: `python -m pip install -e .`. Import: `from lib_vis import Frame, FrameQuality, measure_quality, pair_frames, CameraIntrinsics`. Pozostałe moduły są planowane; nie opublikowano wydania. Brak akwizycji sprzętowej, estymacji kalibracji, dystorsji i rejestracji przestrzennej.

## Licencja

Kod własny i własna dokumentacja: [Apache-2.0](LICENSE). Materiały zewnętrzne zachowują własne warunki. Licencja nie oznacza zatwierdzonego wydania.
