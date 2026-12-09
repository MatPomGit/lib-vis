# Odbiorcy

- lib-eye (przygotowanie klatek, bez wyznaczania spojrzenia): **PROPOSED**, bez potwierdzonego wdrożenia.
- lib-exp (bodźce i wideo eksperymentalne): **PROPOSED**, bez potwierdzonego wdrożenia.
- lib-vlm (przygotowanie obrazu do inferencji): **PROPOSED**, bez potwierdzonego wdrożenia.
- ARC-Robo: **SYNTHETIC_OFFLINE_PASS** w zestawie przypiętych submodułów, bez sprzętu.

[app-robo-perception](https://github.com/MatPomGit/app-robo-perception/blob/74ec876d1adb95c0c4ca27da0fccae31b1f87334/requirements.txt) używa `lib-vis @ 30e2273f36b7e0f0be439af742d45fc54a7bc4a4` do analizy jakości i parowania ramek offline. [CI odbiorcy](https://github.com/MatPomGit/app-robo-perception/actions/runs/46293580715) przeszło; nie potwierdza akwizycji z fizycznych czujników ani gotowości do wydania.

Kandydat 0.2.1 obejmuje syntetyczny test kontraktu używanego przez aplikację w `tests/test_perception.py`. Wynik testu bibliotecznego nie oznacza uruchomienia całej aplikacji na nowym SHA. Pin odbiorcy pozostaje zachowany. CI pobiera dokładny SHA aplikacji wskazany powyżej do katalogu tymczasowego, instaluje wyłącznie wheel kandydata i wykonuje jej `test_perception_cli.py`; nie uruchamia instalacji z historycznego requirements.txt. Wynik wymaga potwierdzenia na nowym HEAD. Test obejmuje offline CLI oraz logikę analizy GUI, nie okno GUI ani sprzęt.
