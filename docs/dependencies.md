# Zależności

Celem jest reuse istniejących, licencjonowanych narzędzi ekosystemu zamiast własnej implementacji niskiego poziomu.

Kandydaci: OpenCV, Pillow, FFmpeg oraz API urządzenia po potwierdzeniu SDK.

To **kandydaci**, nie zależności zainstalowane. Aktualny pakiet Python ma zerową liczbę zależności wykonawczych; wymagania budowania PEP 517 definiuje `pyproject.toml`. Brak lockfile. Narzędzie `build` jest zależnością CI, a nie runtime. Przed wdrożeniem zweryfikować kompatybilność, licencję, wersję, zależności przechodnie, SHA i test z rzeczywistą instalacją.
