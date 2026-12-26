# NG Backtest

Aplikacja do backtestu i śledzenia pozycji na gazie ziemnym. PWA na GitHub Pages.

## Zasady
- Odpowiadaj po polsku i krótko.
- Jedna aplikacja, żadnych osobnych stron.
- Wszystko po polsku, daty DD.MM.RRRR, styl Apple, jasny i ciemny motyw, menu boczne na szerokim ekranie i dolne na małym.
- Wszystko liczy się na żywo. Zielony = wzrost/Long, czerwony = spadek/Short.
- Większe zadania etapami od najmniejszych zmian. Na końcu: co zrobione, co zostało.
- Po każdej zmianie podbij `<meta name="app-version">` w `index.html`.

## Stan obecny
`index.html` to stary kod plus warstwy dopisane poprawkami (dużo bloków `try{}` w jednym skrypcie, część starego ekranu ukryta CSS-em, podmieniane funkcje).

## Zadanie: przepisać na czysto
1. Na osobnej gałęzi. Najpierw testy obecnego zachowania (Playwright: każda zakładka i podzakładka, tryb demo i prawdziwy).
2. Moduły: `app/silnik.js` i `app/wzorce.js` (logika bez DOM), `app/dane.js` (zapis), `app/ui/*.js` (po jednym na zakładkę), `app/style.css`.
3. Testy silnika w `node --test`: wejście na otwarciu następnej świecy, SL przed TP, przerwy w danych, jedna pozycja naraz w strategii, koszty, symulacja kapitału.
4. `sw.js` zapisuje dziś offline tylko stronę główną. Po podziale na pliki musi zapisywać wszystkie.
5. Nie usuwaj funkcji. Porównaj ekrany przed i po, potem otwórz pull request.
6. Po zakończeniu usuń `.github/workflows/patch.yml` (obejście do poprawek z czatu).

## Funkcje do zachowania
- Wybór trybu demo / prawdziwe dane (osobny zapis), reset demo, instalacja PWA, aktualizacja, pomoc i „?” przy pojęciach, dzwonek z powiadomieniami.
- Aktualna: portfel, kilka pozycji z wybraną strategią, dziennik, pasek świec z „co jeśli”, karty strategii BRAĆ / OSTROŻNIE / NIE BRAĆ.
- Historia: edytor świec (blokada „Edytuj świece”), import CSV, kalendarz i porównanie strategii.
- Strategia: Moja (osobno Long i Short), Automatyczne, Symulacja (reinwestycja i stała kwota), Wzorce.
- Dane: koszty (spread w %, noc Long/Short, kontrakty, przymusowe zamknięcie), eksport i import.
- Sortowanie i filtry na listach.

## Zapis
`localStorage`: `ng-backtest-v1` (w demo z `-demo`), dalej sufiksy `-s` strategia, `-c` koszty, `-ps` pozycje, `-pl` zrealizowane, `-j` dziennik, `-a` kryteria automatu, `-n` powiadomienia. Świece: IndexedDB `hc` (`hc-demo`). Tryb: `sessionStorage` `ng-mode`.

Na 25.12.2026 właściciel nie miał jeszcze własnych danych. Przed zmianą formatu zapytaj, czy nadal tak jest.

## Znane braki
- Powiadomienia po zamknięciu aplikacji wymagają serwera.
- Wielkość pozycji (20% i 5% portfela) to założenie do potwierdzenia.
