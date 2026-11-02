"""Pokersimulator: fuenf Karten ziehen, Kombination bestimmen, Statistik.

Aufbauend auf der Lotto-Aufgabe: Die Karten werden mit derselben Logik
gezogen (Tauschen statt Entfernen), dadurch kann keine Karte doppelt
vorkommen.
"""

import random
from math import comb

# ---------------------------------------------------------------------------
# Modellierung der Karten
# Eine Karte ist ein Tupel (wert, farbe), z. B. (14, "Pik") = Pik-Ass.
# Tupel sind unveraenderlich (immutable): eine Karte aendert sich nie.
# Werte: 2 bis 10 normal, 11 = Bube, 12 = Dame, 13 = Koenig, 14 = Ass.
# ---------------------------------------------------------------------------
FARBEN = ["Herz", "Karo", "Pik", "Kreuz"]
KARTEN_NAMEN = {11: "Bube", 12: "Dame", 13: "Koenig", 14: "Ass"}

# Kombinationen von stark nach schwach.
KOMBINATIONEN = [
    "Royal Flush",
    "Straight Flush",
    "Poker (Vierling)",
    "Full House",
    "Flush",
    "Strasse",
    "Drilling",
    "Zwei Paare",
    "Ein Paar",
    "High Card",
]

# Exakte Anzahl der Haende pro Kombination (Kombinatorik, 5 aus 52).
# Die Summe aller Haende ist comb(52, 5) = 2 598 960.
MOEGLICHKEITEN = {
    "Royal Flush": 4,
    "Straight Flush": 36,
    "Poker (Vierling)": 624,
    "Full House": 3744,
    "Flush": 5108,
    "Strasse": 10200,
    "Drilling": 54912,
    "Zwei Paare": 123552,
    "Ein Paar": 1098240,
    "High Card": 1302540,
}
ALLE_HAENDE = comb(52, 5)

STANDARD_ANZAHL_SPIELE = 100000


def erstelle_kartenstapel() -> list:
    """Erzeugt alle 52 Karten (4 Farben x 13 Werte)."""
    return [(wert, farbe) for farbe in FARBEN for wert in range(2, 15)]


def ziehe_karten(anzahl: int = 5) -> list:
    """Zieht zufaellig 'anzahl' verschiedene Karten (wie beim Lotto)."""
    stapel = erstelle_kartenstapel()
    letzte = len(stapel) - 1                   # Ende des Ziehbereichs

    for _ in range(anzahl):
        index = random.randint(0, letzte)      # nur im Ziehbereich wuerfeln
        stapel[index], stapel[letzte] = stapel[letzte], stapel[index]
        letzte -= 1                            # Ziehbereich wird kleiner

    return stapel[letzte + 1:]                 # alles dahinter = gezogen


def kartenname(karte: tuple) -> str:
    """Gibt eine Karte lesbar aus, z. B. 'Dame Herz' oder '7 Pik'."""
    wert, farbe = karte
    return f"{KARTEN_NAMEN.get(wert, str(wert))} {farbe}"


# ---------------------------------------------------------------------------
# Hilfsfunktionen
# ---------------------------------------------------------------------------
def zaehle_werte(hand: list) -> dict:
    """Zaehlt, wie oft jeder Kartenwert in der Hand vorkommt."""
    haeufigkeit = {}
    for wert, _ in hand:
        haeufigkeit[wert] = haeufigkeit.get(wert, 0) + 1
    return haeufigkeit


def gleiche_werte(hand: list) -> list:
    """Sortierte Liste der Haeufigkeiten.

    Beispiele: Full House -> [3, 2], Zwei Paare -> [2, 2, 1].
    """
    return sorted(zaehle_werte(hand).values(), reverse=True)


# ---------------------------------------------------------------------------
# Eine Funktion pro Kombination
# ---------------------------------------------------------------------------
def ist_paar(hand: list) -> bool:
    """Genau ein Paar (zwei gleiche Werte, Rest verschieden)."""
    return gleiche_werte(hand) == [2, 1, 1, 1]


def ist_zwei_paare(hand: list) -> bool:
    """Zwei verschiedene Paare."""
    return gleiche_werte(hand) == [2, 2, 1]


def ist_drilling(hand: list) -> bool:
    """Drei gleiche Werte, Rest verschieden."""
    return gleiche_werte(hand) == [3, 1, 1]


def ist_full_house(hand: list) -> bool:
    """Drilling plus Paar."""
    return gleiche_werte(hand) == [3, 2]


def ist_poker(hand: list) -> bool:
    """Vier gleiche Werte (in Deutsch 'Poker' oder Vierling)."""
    return gleiche_werte(hand) == [4, 1]


def ist_flush(hand: list) -> bool:
    """Alle fuenf Karten haben dieselbe Farbe (Flash)."""
    farben = {farbe for _, farbe in hand}      # Set: jede Farbe nur einmal
    return len(farben) == 1


def ist_strasse(hand: list) -> bool:
    """Fuenf aufeinanderfolgende Werte (Ass zaehlt hoch oder als 1)."""
    werte = sorted(wert for wert, _ in hand)
    if len(set(werte)) != 5:                   # doppelte Werte: keine Strasse
        return False
    if werte[-1] - werte[0] == 4:              # z. B. 5, 6, 7, 8, 9
        return True
    return werte == [2, 3, 4, 5, 14]           # Ass als 1: A, 2, 3, 4, 5


def ist_straight_flush(hand: list) -> bool:
    """Strasse und Flush gleichzeitig."""
    return ist_strasse(hand) and ist_flush(hand)


def ist_royal_flush(hand: list) -> bool:
    """Straight Flush von 10 bis Ass."""
    niedrigste = min(wert for wert, _ in hand)
    return ist_straight_flush(hand) and niedrigste == 10


def auswerten(hand: list) -> str:
    """Bestimmt die beste Kombination (von stark nach schwach pruefen)."""
    if ist_royal_flush(hand):
        return "Royal Flush"
    elif ist_straight_flush(hand):
        return "Straight Flush"
    elif ist_poker(hand):
        return "Poker (Vierling)"
    elif ist_full_house(hand):
        return "Full House"
    elif ist_flush(hand):
        return "Flush"
    elif ist_strasse(hand):
        return "Strasse"
    elif ist_drilling(hand):
        return "Drilling"
    elif ist_zwei_paare(hand):
        return "Zwei Paare"
    elif ist_paar(hand):
        return "Ein Paar"
    else:
        return "High Card"


# ---------------------------------------------------------------------------
# Simulation und Auswertung
# ---------------------------------------------------------------------------
def simuliere(anzahl_spiele: int) -> dict:
    """Spielt 'anzahl_spiele' Haende und zaehlt jede Kombination."""
    statistik = {name: 0 for name in KOMBINATIONEN}
    for _ in range(anzahl_spiele):
        kombination = auswerten(ziehe_karten())
        statistik[kombination] += 1
    return statistik


def gib_ergebnis_aus(statistik: dict, anzahl_spiele: int) -> None:
    """Tabelle: Anzahl, simulierter Anteil und exakter Anteil in Prozent."""
    print(f"\n{'Kombination':<18}{'Anzahl':>8}"
          f"{'Simuliert %':>14}{'Exakt %':>11}")
    print("-" * 51)
    for name in KOMBINATIONEN:
        anzahl = statistik[name]
        simuliert = anzahl / anzahl_spiele * 100
        exakt = MOEGLICHKEITEN[name] / ALLE_HAENDE * 100
        print(f"{name:<18}{anzahl:>8}{simuliert:>14.4f}{exakt:>11.4f}")


def frage_anzahl_spiele() -> int:
    """Fragt die Spielanzahl ab (Enter = Standardwert, Fehler abfangen)."""
    eingabe = input(f"Anzahl Spiele (Enter = {STANDARD_ANZAHL_SPIELE}): ")
    if eingabe.strip() == "":
        return STANDARD_ANZAHL_SPIELE
    try:
        anzahl = int(eingabe)
    except ValueError:
        print("Keine ganze Zahl, nehme den Standardwert.")
        return STANDARD_ANZAHL_SPIELE
    if anzahl < 1:
        print("Zahl muss groesser als 0 sein, nehme den Standardwert.")
        return STANDARD_ANZAHL_SPIELE
    return anzahl


def main() -> None:
    hand = ziehe_karten()
    print("\nBeispielhand:", ", ".join(kartenname(karte) for karte in hand))
    print("Kombination:", auswerten(hand))

    anzahl_spiele = frage_anzahl_spiele()
    print(f"Simuliere {anzahl_spiele} Spiele ...")
    statistik = simuliere(anzahl_spiele)
    gib_ergebnis_aus(statistik, anzahl_spiele)
    #Exakte Werte Vergleich: https://en.wikipedia.org/wiki/Poker_probability


if __name__ == "__main__":
    main()