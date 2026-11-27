# Pokersimulator: Erklärung Zeile für Zeile

Die Zeilennummern gelten für `poker_simulator.py` (271 Zeilen).
Leerzeilen und reine Trennlinien (`# -----`) sind nicht aufgeführt.

## Wo steckt welches Kriterium?

| Kriterium | Wo im Code |
|---|---|
| `main` | Zeile 194 bis 267, Start in Zeile 270 und 271 |
| `input` im Terminal | Zeile 254 |
| f-Strings, Float auf 2 Stellen | Zeile 187 und 188 (`:>10.2f`, `:>9.2f`) |
| keine globalen Variablen | Auf Modulebene stehen nur `import`, Funktionen und der Start. Alle Daten entstehen in `main()`. |
| keine Fixwerte in Methoden außer `main()` | Alle Werte (Farben, 52 Karten, Handgröße 5, Muster, 100000, Namen) stehen in Zeile 195 bis 240 und werden als Parameter übergeben. |
| pytest | Datei `test_poker_simulator.py` (28 Tests) |
| Type Hints in den Methodenköpfen | jede `def`-Zeile, z. B. Zeile 16, 23, 40 |
| `try/except` in `main()` | Zeile 255 bis 259 |
| Ternary mit Tupel | Zeile 262 |
| Ternary mit Dictionary | Zeile 186 |

## Zeilen 1 bis 10: Kopf

| Zeile | Erklärung |
|---|---|
| 1 | Shebang: unter Linux/macOS startet das Skript direkt mit `python3`. Für PyCharm nur ein Kommentar. |
| 2 bis 7 | Docstring (Beschreibung der Datei, dreifache Anführungszeichen). |
| 9 | `import random` lädt das Modul für Zufallszahlen (`random.randint`). |
| 10 | `from math import comb`: `comb(n, k)` berechnet "n über k", also wie viele verschiedene Hände es gibt. |

## Karten (Zeilen 16 bis 43)

| Zeile | Erklärung |
|---|---|
| 16, 17 | Kopf von `erstelle_kartenstapel`. Parameter mit Typ (`list`, `int`), Rückgabetyp nach `->`. Nichts ist fest eingebaut: Farben und Wertebereich kommen von außen. |
| 18 | Docstring. |
| 19, 20 | List Comprehension mit zwei `for`: für jede Farbe jeden Wert von `niedrigster_wert` bis `hoechster_wert`. `+ 1`, weil `range` das Ende nicht mitzählt. Ergebnis sind Tupel wie `(14, "Pik")`. |
| 23 | Kopf von `ziehe_karten`: bekommt den Stapel und die Anzahl, gibt eine Liste zurück. |
| 24 bis 28 | Docstring. |
| 29 | `list(kartenstapel)` macht eine **Kopie**. Ohne Kopie würde die Funktion den Originalstapel durcheinanderbringen, weil Listen veränderbar (mutable) sind und nur die Referenz übergeben wird. |
| 30 | `letzte` ist der Index der letzten noch ziehbaren Karte (Grenze des Ziehbereichs). |
| 32 | Schleife, die `anzahl` Mal läuft. `_` heißt: die Zählvariable wird nicht gebraucht. |
| 33 | Zufälliger Index, nur innerhalb des Ziehbereichs (`0` bis `letzte`). |
| 34 | Tausch: die gezogene Karte geht ans Ende des Ziehbereichs (Tuple-Swap in einer Zeile). |
| 35 | Ziehbereich wird um 1 kleiner, die gezogene Karte kann nicht mehr gezogen werden. |
| 37 | Alles hinter der Grenze sind die gezogenen Karten (Slicing). |
| 40 | Kopf von `kartenname`: Karte und Wörterbuch der Bildkarten (Bube, Dame, ...). |
| 42 | Auspacken (Unpacking): Das Tupel wird in `wert` und `farbe` zerlegt. |
| 43 | f-String. `bild_namen.get(wert, wert)` liefert "Dame" für 12, bei Zahlenkarten wie 7 den zweiten Wert, also die Zahl selbst. |

## Hilfsfunktionen (Zeilen 49 bis 67)

| Zeile | Erklärung |
|---|---|
| 49 bis 54 | `zaehle_werte` baut ein Dictionary `Wert -> Anzahl`. |
| 51 | Leeres Dictionary. |
| 52 | `for wert, _ in hand`: Jede Karte wird zerlegt, die Farbe wird hier nicht gebraucht (`_`). |
| 53 | `get(wert, 0)` liefert 0, wenn der Wert noch nicht vorkam, dann `+ 1`. So wird gezählt. |
| 54 | Rückgabe des Dictionarys. |
| 57 bis 62 | `gleiche_werte` macht aus den Häufigkeiten eine absteigend sortierte Liste: Full House ergibt `[3, 2]`, zwei Paare `[2, 2, 1]`. Das ist der Schlüssel zum Erkennen der meisten Kombinationen. |
| 62 | `.values()` sind die Anzahlen, `sorted(..., reverse=True)` sortiert absteigend. |
| 65 bis 67 | `berechne_prozent`: Anteil in Prozent. `* 100` ist die Definition von Prozent, kein Fixwert des Spiels. |

## Kombinationen (Zeilen 73 bis 140)

| Zeile | Erklärung |
|---|---|
| 73 bis 79 | `ist_muster`: Eine Funktion für Paar, zwei Paare, Drilling, Full House und Poker. Sie vergleicht die Häufigkeitsliste mit dem übergebenen Muster. Die Muster stehen in `main()`. |
| 82 bis 85 | `ist_flush`: alle Karten gleiche Farbe. |
| 84 | Set Comprehension: Ein Set enthält jede Farbe nur einmal. |
| 85 | Bleibt genau eine Farbe übrig, ist es ein Flush (Flash). |
| 88 | `ist_strasse` bekommt zusätzlich die Spielregeln. |
| 90 | Handgröße aus den Regeln (5). |
| 91 | Alle Werte der Hand, aufsteigend sortiert (Generatorausdruck in `sorted`). |
| 92, 93 | Kommt ein Wert doppelt vor, kann es keine Straße sein. |
| 94, 95 | Normale Straße: Der größte Wert minus der kleinste Wert ist Handgröße minus 1 (z. B. 9 - 5 = 4). |
| 97 bis 100 | Sonderfall: Ass kann auch als niedrigste Karte zählen (Ass, 2, 3, 4, 5). Zeile 98 baut die Liste `[2, 3, 4, 5]`, Zeile 99 hängt das Ass (14) an, Zeile 100 vergleicht. |
| 103 bis 105 | `ist_straight_flush`: Straße **und** Flush. |
| 108 bis 112 | `ist_royal_flush`: Straight Flush, der bei der höchsten Karte endet. |
| 110 | Niedrigste Karte der Hand. |
| 111 | Bei einem Royal Flush muss sie 14 - 5 + 1 = 10 sein. |
| 115 bis 119 | `auswerten`: Rückgabe ist ein Schlüssel wie `"full_house"` (str). |
| 120 | Kürzel für die Muster aus den Regeln. |
| 121 bis 140 | `if / elif / else`-Kette von **stark nach schwach**. Die Reihenfolge ist wichtig, denn ein Straight Flush ist auch ein Flush und eine Straße. Das erste passende Ergebnis zählt, `return` beendet die Funktion sofort. |

## Simulation, Eingabe, Ausgabe (Zeilen 146 bis 188)

| Zeile | Erklärung |
|---|---|
| 146, 147 | Kopf von `simuliere`, Rückgabe ist ein Dictionary. |
| 149 | Dict Comprehension: Für jede Kombination ein Zähler mit Startwert 0. Die Schlüssel kommen aus `namen`. |
| 150 | Schleife über alle Spiele. |
| 151 | Eine Hand ziehen. |
| 152 | Die Hand auswerten und den passenden Zähler um 1 erhöhen. |
| 153 | Rückgabe der Statistik. |
| 156 bis 168 | `lese_anzahl` wandelt den Text der Eingabe in eine Zahl um. |
| 162 | `.strip()` entfernt Leerzeichen am Rand. |
| 163, 164 | Leere Eingabe: Standardwert. |
| 165 | `int(text)` löst bei Buchstaben oder Kommazahlen selbst einen `ValueError` aus. |
| 166, 167 | Zahlen kleiner als 1 sind unsinnig: Mit `raise` wird selbst ein `ValueError` ausgelöst. |
| 168 | Gültige Zahl zurückgeben. |
| 171 bis 173 | Kopf von `gib_ergebnis_aus` (6 Parameter, Rückgabe `None`, weil nur gedruckt wird). |
| 175, 176 | Kopfzeile der Tabelle mit f-Strings. `:<18` ist linksbündig mit Breite 18, `:>8` rechtsbündig mit Breite 8. |
| 177 | Gibt eine Leerzeile und die Kopfzeile aus. |
| 178 | Trennlinie genauso lang wie die Kopfzeile (`len(kopf)`), also ohne Fixwert. |
| 179 | Schleife über die Schlüssel von `namen` (in der Reihenfolge stark nach schwach). |
| 180 | Simulierte Anzahl dieser Kombination. |
| 181 | Anteil in Prozent aus der Simulation. |
| 182 | Exakter Anteil in Prozent aus den berechneten Möglichkeiten. |
| 183 | Erwartete Anzahl: exakter Anteil mal Spielanzahl. |
| 184 | Ist die Abweichung höchstens `toleranz` Prozentpunkte? Ergebnis ist `True` oder `False`. |
| 185, 186 | **Ternary mit Dictionary**: `{True: "ok", False: "Abweichung"}[ist_nah]` wählt den Text über den Wahrheitswert als Schlüssel. |
| 187, 188 | Zeile der Tabelle. `:>10.2f` bedeutet: Kommazahl (float), rechtsbündig, Breite 10, **2 Nachkommastellen**. |

## main (Zeilen 194 bis 267)

| Zeile | Erklärung |
|---|---|
| 194 | `main()` ist der einzige Ort mit Fixwerten. |
| 195 | Die vier Farben. |
| 196 | Namen der Bildkarten (11 bis 14). |
| 197 | Standard-Spielanzahl. |
| 198 | Erlaubte Abweichung zwischen Simulation und Exakt in Prozentpunkten. |
| 201 bis 212 | Anzeigenamen. Ein Dictionary behält die Reihenfolge, daher ist sie auch die Rangfolge. |
| 215 bis 226 | Spielregeln: niedrigster Wert 2, höchster Wert 14 (Ass), 5 Karten pro Hand und die Häufigkeitsmuster. |
| 229 bis 240 | Exakte Anzahl der Hände je Kombination aus der Kombinatorik. |
| 242, 243 | Erzeugt den Kartenstapel (52 Karten). |
| 244 | Zahl aller möglichen Hände: `comb(52, 5)` = 2.598.960. |
| 245 | `assert` prüft, dass die Summe aller Möglichkeiten dazu passt. Bei einem Tippfehler bricht das Programm sofort ab. |
| 248 | Eine Beispielhand ziehen. |
| 249 | Die Karten mit `", ".join(...)` zu einem Text verbinden (Generatorausdruck). |
| 250, 251 | Beispielhand und ihre Kombination ausgeben. |
| 254 | **input** im Terminal. Die Eingabe ist immer ein String. |
| 255 bis 259 | **try / except**: Zeile 256 versucht die Umwandlung. Bei `ValueError` (Zeile 257) wird eine Meldung ausgegeben (Zeile 258) und der Standardwert verwendet (Zeile 259). |
| 261, 262 | **Ternary mit Tupel**: `("Spiele", "Spiel")[anzahl_spiele == 1]`. `False` ist 0, `True` ist 1, der Wahrheitswert wird also zum Index. Bei genau einem Spiel kommt "Spiel". |
| 263 | Ausgabe, dass die Simulation läuft. |
| 265 | Simulation durchführen. |
| 266, 267 | Tabelle ausgeben. |
| 270, 271 | `if __name__ == "__main__":` startet `main()` nur bei direktem Start, nicht beim Import (z. B. durch pytest). |

## Zum Ternary Operator

Die normale Form (`a if bedingung else b`) kennst du schon. Die Varianten mit Tupel und Dictionary funktionieren so:

```python
wort = ("Spiele", "Spiel")[anzahl == 1]            # Tupel: (falsch, wahr)[bedingung]
text = {True: "ok", False: "Abweichung"}[ist_nah]  # Dictionary: Schlüssel True/False
```

Wichtig: Bei Tupel und Dictionary werden **beide** Werte immer berechnet, bei `a if b else c` nur der passende. Das kann bei Funktionsaufrufen oder Divisionen durch 0 einen Unterschied machen.

## pytest: test_poker_simulator.py

| Teil | Erklärung |
|---|---|
| `import pytest` und `from poker_simulator import (...)` | Die Funktionen aus dem Programm werden geladen. Dank Zeile 270 startet dabei nicht das Programm. |
| `@pytest.fixture` (`farben`, `regeln`, `stapel`) | Vorbereitete Testdaten. pytest übergibt sie automatisch an Tests mit gleichnamigem Parameter. |
| `test_...`-Funktionen | pytest findet alle Funktionen mit diesem Namen. `assert` ist die Prüfung: Ist sie falsch, ist der Test rot. |
| `@pytest.mark.parametrize` bei `test_auswerten` | Ein Test läuft mit 11 festen Händen (jede Kombination, auch Ass als niedrigste Karte). |
| `pytest.raises(ValueError)` | Prüft, dass `lese_anzahl` bei `"abc"`, `"3.5"`, `"0"` und `"-4"` den Fehler wirft. |
| Testdaten | Die festen Hände und Regeln stehen absichtlich fest in den Tests. Das gehört zum Testen dazu. |

Starten: Im PyCharm-Terminal `pip install pytest` (einmalig), dann `pytest` im Projektordner.

## Git

```
git add poker_simulator.py test_poker_simulator.py ERKLAERUNG.md
git commit -m "Poker: main, Eingabe, keine Globals, pytest, Ternary"
```
