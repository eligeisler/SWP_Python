"""pytest-Tests fuer poker_simulator.py

Starten:  pytest          (im Projektordner, Terminal in PyCharm)
          oder Rechtsklick auf die Datei -> "Run 'pytest in test_poker...'"
Die Testdaten (feste Haende, Regeln) stehen hier absichtlich fest im Test.
"""

import pytest

from poker_simulator import (
    auswerten,
    berechne_prozent,
    erstelle_kartenstapel,
    gleiche_werte,
    ist_flush,
    ist_muster,
    ist_royal_flush,
    ist_strasse,
    kartenname,
    lese_anzahl,
    simuliere,
    zaehle_werte,
    ziehe_karten,
)


@pytest.fixture
def farben() -> list:
    return ["Herz", "Karo", "Pik", "Kreuz"]


@pytest.fixture
def regeln() -> dict:
    return {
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


@pytest.fixture
def stapel(farben, regeln) -> list:
    return erstelle_kartenstapel(farben, regeln["niedrigster_wert"],
                                 regeln["hoechster_wert"])


# --- Karten ----------------------------------------------------------------
def test_stapel_hat_52_verschiedene_karten(stapel):
    assert len(stapel) == 52
    assert len(set(stapel)) == 52


def test_ziehe_karten_fuenf_verschiedene(stapel):
    for _ in range(200):
        hand = ziehe_karten(stapel, 5)
        assert len(hand) == 5
        assert len(set(hand)) == 5             # keine Karte doppelt


def test_ziehe_karten_veraendert_stapel_nicht(stapel):
    kopie = list(stapel)
    ziehe_karten(stapel, 5)
    assert stapel == kopie


def test_kartenname():
    bild_namen = {12: "Dame"}
    assert kartenname((12, "Herz"), bild_namen) == "Dame Herz"
    assert kartenname((7, "Pik"), bild_namen) == "7 Pik"


# --- Hilfsfunktionen -------------------------------------------------------
def test_zaehle_werte_und_gleiche_werte():
    hand = [(4, "Herz"), (4, "Karo"), (4, "Pik"), (8, "Kreuz"), (8, "Herz")]
    assert zaehle_werte(hand) == {4: 3, 8: 2}
    assert gleiche_werte(hand) == [3, 2]


def test_berechne_prozent():
    assert berechne_prozent(25, 200) == 12.5


# --- Kombinationen ---------------------------------------------------------
def test_ist_muster():
    hand = [(3, "Herz"), (3, "Karo"), (12, "Pik"), (12, "Kreuz"), (8, "Herz")]
    assert ist_muster(hand, [2, 2, 1])
    assert not ist_muster(hand, [3, 2])


def test_ist_flush():
    gleich = [(2, "Karo"), (5, "Karo"), (7, "Karo"), (9, "Karo"),
              (13, "Karo")]
    gemischt = [(2, "Karo"), (5, "Herz"), (7, "Karo"), (9, "Karo"),
                (13, "Karo")]
    assert ist_flush(gleich)
    assert not ist_flush(gemischt)


def test_ist_strasse(regeln):
    normal = [(6, "Herz"), (7, "Karo"), (8, "Pik"), (9, "Kreuz"), (10, "Herz")]
    ass_unten = [(14, "Herz"), (2, "Karo"), (3, "Pik"), (4, "Kreuz"),
                 (5, "Herz")]
    keine = [(2, "Herz"), (3, "Karo"), (4, "Pik"), (5, "Kreuz"), (7, "Herz")]
    paar = [(6, "Herz"), (6, "Karo"), (7, "Pik"), (8, "Kreuz"), (9, "Herz")]
    assert ist_strasse(normal, regeln)
    assert ist_strasse(ass_unten, regeln)
    assert not ist_strasse(keine, regeln)
    assert not ist_strasse(paar, regeln)


def test_ist_royal_flush(regeln):
    royal = [(10, "Herz"), (11, "Herz"), (12, "Herz"), (13, "Herz"),
             (14, "Herz")]
    straight_flush = [(5, "Pik"), (6, "Pik"), (7, "Pik"), (8, "Pik"),
                      (9, "Pik")]
    assert ist_royal_flush(royal, regeln)
    assert not ist_royal_flush(straight_flush, regeln)


@pytest.mark.parametrize("hand, erwartet", [
    ([(10, "Herz"), (11, "Herz"), (12, "Herz"), (13, "Herz"), (14, "Herz")],
     "royal_flush"),
    ([(5, "Pik"), (6, "Pik"), (7, "Pik"), (8, "Pik"), (9, "Pik")],
     "straight_flush"),
    ([(9, "Herz"), (9, "Karo"), (9, "Pik"), (9, "Kreuz"), (3, "Herz")],
     "poker"),
    ([(4, "Herz"), (4, "Karo"), (4, "Pik"), (8, "Kreuz"), (8, "Herz")],
     "full_house"),
    ([(2, "Karo"), (5, "Karo"), (7, "Karo"), (9, "Karo"), (13, "Karo")],
     "flush"),
    ([(6, "Herz"), (7, "Karo"), (8, "Pik"), (9, "Kreuz"), (10, "Herz")],
     "strasse"),
    ([(14, "Herz"), (2, "Karo"), (3, "Pik"), (4, "Kreuz"), (5, "Herz")],
     "strasse"),
    ([(7, "Herz"), (7, "Karo"), (7, "Pik"), (2, "Kreuz"), (11, "Herz")],
     "drilling"),
    ([(3, "Herz"), (3, "Karo"), (12, "Pik"), (12, "Kreuz"), (8, "Herz")],
     "zwei_paare"),
    ([(10, "Herz"), (10, "Karo"), (2, "Pik"), (6, "Kreuz"), (13, "Herz")],
     "paar"),
    ([(2, "Herz"), (5, "Karo"), (9, "Pik"), (11, "Kreuz"), (13, "Herz")],
     "high_card"),
])
def test_auswerten(hand, erwartet, regeln):
    assert auswerten(hand, regeln) == erwartet


# --- Simulation ------------------------------------------------------------
def test_simuliere_zaehlt_alle_spiele(stapel, regeln):
    namen = {"royal_flush": "x", "straight_flush": "x", "poker": "x",
             "full_house": "x", "flush": "x", "strasse": "x",
             "drilling": "x", "zwei_paare": "x", "paar": "x",
             "high_card": "x"}
    statistik = simuliere(stapel, 500, regeln, namen)
    assert sum(statistik.values()) == 500
    assert set(statistik) == set(namen)


# --- Eingabe ---------------------------------------------------------------
def test_lese_anzahl_gueltig():
    assert lese_anzahl("250", 100000) == 250
    assert lese_anzahl("  7  ", 100000) == 7


def test_lese_anzahl_leer_ergibt_standard():
    assert lese_anzahl("", 100000) == 100000
    assert lese_anzahl("   ", 100000) == 100000


@pytest.mark.parametrize("eingabe", ["abc", "3.5", "0", "-4"])
def test_lese_anzahl_ungueltig(eingabe):
    with pytest.raises(ValueError):
        lese_anzahl(eingabe, 100000)
