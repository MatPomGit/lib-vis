# Instalacja

Python 3.11+, brak zewnętrznych zależności wykonawczych. W katalogu repozytorium:

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
```

Import: `from lib_vis import Frame, CameraIntrinsics, pair_frames, measure_quality`. Wersja rozwojowa, bez opublikowanego wydania. Nie wymaga kamery ani ROS 2. Konfiguracji urządzeń i haseł nie przechowywać w repozytorium.
