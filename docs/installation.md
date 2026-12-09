# Instalacja

Python 3.11+, brak zewnętrznych zależności wykonawczych. W katalogu repozytorium:

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
```

Import: `from lib_vis import Frame, CameraIntrinsics, pair_frames, measure_quality`. Wersja rozwojowa, bez opublikowanego wydania. Nie wymaga kamery ani ROS 2. Konfiguracji urządzeń i haseł nie przechowywać w repozytorium.

## Weryfikacja pakietu

W publicznym CI budowane są sdist i wheel (wheel z sdist), a wheel jest instalowany bez indeksu i zależności w nowym venv. Testy `test_perception.py` w trybie `LIB_VIS_INSTALLED_TEST=1` sprawdzają import spoza drzewa źródeł, wersję, kontrakt API i regresję. Hash obu artefaktów trafia wyłącznie do logu CI; artefakty nie są publikowane.

Wymagania PEP 517 są przypięte w `pyproject.toml`; CI przypina również frontend i jego zależności. Instalacja wheel pozostaje bez sieci. Test odbiorcy pobiera wyłącznie konkretną rewizję publicznego repozytorium i nie modyfikuje manifestu zależności.
