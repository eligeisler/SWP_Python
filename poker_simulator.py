#!/usr/bin/env python3
"""Pokersimulator: fuenf Karten ziehen, Kombination bestimmen, Statistik.

Regeln fuer diese Datei:
- keine globalen Variablen (nur Funktionen und der Start am Ende)
- alle Fixwerte stehen NUR in main() und werden als Parameter weitergegeben
"""

import random
from math import comb


# ---------------------------------------------------------------------------
# Karten: eine Karte ist ein Tupel (wert, farbe), z. B. (14, "Pik")
# ---------------------------------------------------------------------------
def erstelle_kartenstapel(farben: list, niedrigster_wert: int,
                          hoechster_wert: int) -> list:
    """Erzeugt alle Karten: jede Farbe mit jedem Wert."""
    return [(wert, farbe) for farbe in farben
            for wert in range(niedrigster_wert, hoechster_wert + 1)]


def ziehe_karten(kartenstapel: list, anzahl: int) -> list:
    """Zieht zufaellig 'anzahl' verschiedene Karten (Tausch-Logik wie Lotto).

    Der uebergebene Stapel bleibt unveraendert, es wird mit einer Kopie
    gearbeitet.
    """
    stapel = list(kartenstapel)                # Kopie (Original bleibt heil)
    letzte = len(stapel) - 1                   # Ende des Ziehbereichs

    for _ in range(anzahl):
        index = random.randint(0, letzte)      # nur im Ziehbereich wuerfeln
        stapel[index], stapel[letzte] = stapel[letzte], stapel[index]
        letzte -= 1                            # Ziehbereich wird kleiner

    return stapel[letzte + 1:]                 # alles dahinter = gezogen


def kartenname(karte: tuple, bild_namen: dict) -> str:
    """Gibt eine Karte lesbar aus, z. B. 'Dame Herz' oder '7 Pik'."""
    wert, farbe = karte
    return f"{bild_namen.get(wert, wert)} {farbe}"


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


def berechne_prozent(teil: int, gesamt: int) -> float:
    """Anteil in Prozent, z. B. 25 von 200 -> 12.5."""
    return teil / gesamt * 100


# ---------------------------------------------------------------------------
# Kombinationen
# ---------------------------------------------------------------------------
def ist_muster(hand: list, muster: list) -> bool:
    """Passt die Haeufigkeit der Werte zum Muster?

    Das Muster kommt aus main(): Paar [2, 1, 1, 1], Zwei Paare [2, 2, 1],
    Drilling [3, 1, 1], Full House [3, 2], Poker (Vierling) [4, 1].
    """
    return gleiche_werte(hand) == muster


def ist_flush(hand: list) -> bool:
    """Alle Karten haben dieselbe Farbe (Flash)."""
    farben = {farbe for _, farbe in hand}      # Set: jede Farbe nur einmal
    return len(farben) == 1


def ist_strasse(hand: list, regeln: dict) -> bool:
    """Aufeinanderfolgende Werte (Ass zaehlt hoch oder als niedrigste)."""
    groesse = regeln["hand_groesse"]
    werte = sorted(wert for wert, _ in hand)
    if len(set(werte)) != groesse:             # doppelte Werte: keine Strasse
        return False
    if werte[-1] - werte[0] == groesse - 1:    # z. B. 5, 6, 7, 8, 9
        return True
    # Ass als niedrigste Karte: Ass, 2, 3, 4, 5
    niedrigster = regeln["niedrigster_wert"]
    ass_unten = list(range(niedrigster, niedrigster + groesse - 1))
    ass_unten.append(regeln["hoechster_wert"])
    return werte == ass_unten


def ist_straight_flush(hand: list, regeln: dict) -> bool:
    """Strasse und Flush gleichzeitig."""
    return ist_strasse(hand, regeln) and ist_flush(hand)


def ist_royal_flush(hand: list, regeln: dict) -> bool:
    """Straight Flush, der bei der hoechsten Karte (Ass) endet."""
    niedrigste = min(wert for wert, _ in hand)
    start_royal = regeln["hoechster_wert"] - regeln["hand_groesse"] + 1
    return ist_straight_flush(hand, regeln) and niedrigste == start_royal


def auswerten(hand: list, regeln: dict) -> str:
    """Bestimmt die beste Kombination (von stark nach schwach pruefen).

    Rueckgabe ist der Schluessel der Kombination, z. B. 'full_house'.
    """
    muster = regeln["muster"]
    if ist_royal_flush(hand, regeln):
        return "royal_flush"
    elif ist_straight_flush(hand, regeln):
        return "straight_flush"
    elif ist_muster(hand, muster["poker"]):
        return "poker"
    elif ist_muster(hand, muster["full_house"]):
        return "full_house"
    elif ist_flush(hand):
        return "flush"
    elif ist_strasse(hand, regeln):
        return "strasse"
    elif ist_muster(hand, muster["drilling"]):
        return "drilling"
    elif ist_muster(hand, muster["zwei_paare"]):
        return "zwei_paare"
    elif ist_muster(hand, muster["paar"]):
        return "paar"
    else:
        return "high_card"


# ---------------------------------------------------------------------------
# Simulation, Eingabe und Ausgabe
# ---------------------------------------------------------------------------
def simuliere(kartenstapel: list, anzahl_spiele: int, regeln: dict,
              namen: dict) -> dict:
    """Spielt 'anzahl_spiele' Haende und zaehlt jede Kombination."""
    statistik = {schluessel: 0 for schluessel in namen}
    for _ in range(anzahl_spiele):
        hand = ziehe_karten(kartenstapel, regeln["hand_groesse"])
        statistik[auswerten(hand, regeln)] += 1
    return statistik


def lese_anzahl(eingabe: str, standard: int) -> int:
    """Wandelt die Eingabe in die Spielanzahl um.

    Leere Eingabe -> Standardwert.
    Keine ganze Zahl oder kleiner als 1 -> ValueError (faengt main() ab).
    """
    text = eingabe.strip()
    if text == "":
        return standard
    anzahl = int(text)                         # ValueError bei Buchstaben
    if anzahl < 1:
        raise ValueError("Die Anzahl muss groesser als 0 sein")
    return anzahl


def gib_ergebnis_aus(statistik: dict, anzahl_spiele: int, namen: dict,
                     moeglichkeiten: dict, alle_haende: int,
                     toleranz: float) -> None:
    """Tabelle mit Anzahl, Erwartung und Prozentwerten (2 Nachkommastellen)."""
    kopf = (f"{'Kombination':<18}{'Anzahl':>8}{'Erwartet':>10}"
            f"{'Sim. %':>9}{'Exakt %':>9}  Status")
    print("\n" + kopf)
    print("-" * len(kopf))
    for schluessel in namen:
        anzahl = statistik[schluessel]
        simuliert = berechne_prozent(anzahl, anzahl_spiele)
        exakt = berechne_prozent(moeglichkeiten[schluessel], alle_haende)
        erwartet = moeglichkeiten[schluessel] / alle_haende * anzahl_spiele
        ist_nah = abs(simuliert - exakt) <= toleranz
        # Ternary mit Dictionary: {True: wenn_wahr, False: wenn_falsch}[bed.]
        status = {True: "ok", False: "Abweichung"}[ist_nah]
        print(f"{namen[schluessel]:<18}{anzahl:>8}{erwartet:>10.2f}"
              f"{simuliert:>9.2f}{exakt:>9.2f}  {status}")


# ---------------------------------------------------------------------------
# main: HIER stehen alle Fixwerte
# ---------------------------------------------------------------------------
def main() -> None:
    farben = ["Herz", "Karo", "Pik", "Kreuz"]
    bild_namen = {11: "Bube", 12: "Dame", 13: "Koenig", 14: "Ass"}
    standard_anzahl = 100000
    toleranz = 0.5                       # erlaubte Abweichung (%-Punkte)

    # Anzeigenamen, von stark nach schwach (Reihenfolge = Rangfolge)
    namen = {
        "royal_flush": "Royal Flush",
        "straight_flush": "Straight Flush",
        "poker": "Poker (Vierling)",
        "full_house": "Full House",
        "flush": "Flush",
        "strasse": "Strasse",
        "drilling": "Drilling",
        "zwei_paare": "Zwei Paare",
        "paar": "Ein Paar",
        "high_card": "High Card",
    }

    # Spielregeln: Wertebereich (Ass = 14), Handgroesse und Haeufigkeitsmuster
    regeln = {
        "niedrigster_wert": 2,
        "hoechster_wert": 14,
        "hand_groesse": 5,
        "muster": {
            "poker": [4, 1],
            "full_house": [3, 2],
            "drilling": [3, 1, 1],
            "zwei_paare": [2, 2, 1],
            "paar": [2, 1, 1, 1],
        },
    }

    # Exakte Anzahl der Haende je Kombination (Kombinatorik)
    moeglichkeiten = {
        "royal_flush": 4,
        "straight_flush": 36,
        "poker": 624,
        "full_house": 3744,
        "flush": 5108,
        "strasse": 10200,
        "drilling": 54912,
        "zwei_paare": 123552,
        "paar": 1098240,
        "high_card": 1302540,
    }

    kartenstapel = erstelle_kartenstapel(farben, regeln["niedrigster_wert"],
                                         regeln["hoechster_wert"])
    alle_haende = comb(len(kartenstapel), regeln["hand_groesse"])
    assert sum(moeglichkeiten.values()) == alle_haende

    # Eine Beispielhand
    hand = ziehe_karten(kartenstapel, regeln["hand_groesse"])
    karten_text = ", ".join(kartenname(karte, bild_namen) for karte in hand)
    print("Beispielhand:", karten_text)
    print("Kombination:", namen[auswerten(hand, regeln)])

    # Eingabe im Terminal, Fehler werden mit try/except abgefangen
    eingabe = input(f"\nAnzahl Spiele (Enter = {standard_anzahl}): ")
    try:
        anzahl_spiele = lese_anzahl(eingabe, standard_anzahl)
    except ValueError:
        print(f"Ungueltige Eingabe '{eingabe}', nehme {standard_anzahl}.")
        anzahl_spiele = standard_anzahl

    # Ternary mit Tupel: (wert_wenn_falsch, wert_wenn_wahr)[bedingung]
    wort = ("Spiele", "Spiel")[anzahl_spiele == 1]
    print(f"Simuliere {anzahl_spiele} {wort} ...")

    statistik = simuliere(kartenstapel, anzahl_spiele, regeln, namen)
    gib_ergebnis_aus(statistik, anzahl_spiele, namen, moeglichkeiten,
                     alle_haende, toleranz)


if __name__ == "__main__":
    main()
