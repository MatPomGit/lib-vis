# Zależności

Celem jest reuse istniejących, licencjonowanych narzędzi ekosystemu zamiast własnej implementacji niskiego poziomu.

Kandydaci: OpenCV, Pillow, FFmpeg oraz API urządzenia po potwierdzeniu SDK.

To **kandydaci**, nie zależności zainstalowane. Aktualny pakiet Python ma zerową liczbę zależności wykonawczych; wymagania budowania PEP 517 definiuje `pyproject.toml`. Brak lockfile. Narzędzie `build` jest zależnością CI, a nie runtime. Przed wdrożeniem zweryfikować kompatybilność, licencję, wersję, zależności przechodnie, SHA i test z rzeczywistą instalacją.

Backend PEP 517 i wheel mają dokładne wersje w `pyproject.toml`; frontend `build` i jego zależności są przypięte w CI. Licencja pakietu: SPDX Apache-2.0 (PEP 639), pliki LICENSE i NOTICE w metadanych dystrybucji. Pełny audyt zależności i uprawnienia wydawcy pozostają bramką release.
