# Daten einlesen Schritt 1
# from reimerei import read_words_from_file
# from reimerei import find_key_vowel_group_and_rest
# from reimerei import map_words_by_key_vowel_group
from reimerei import find_matching_pairs

"""
def test_read_words_empty_file(tmp_path):
    # Leere Datei anlegen
    test_file = tmp_path / "empty.txt"
    test_file.write_text("", encoding="utf-8")

    # Erwartet: leere Liste, weil Datei leer ist
    words = read_words_from_file(str(test_file))
    assert words == []
"""

# Daten einlesen Schritt 2
"""
def test_read_words_non_empty_file(tmp_path):
    test_file = tmp_path / "words.txt"
    test_file.write_text("Baum\nTraum\n\nsingen\n", encoding="utf-8")
    words = read_words_from_file(str(test_file))
    assert words == ["Baum", "Traum", "singen"]
    """

# Maßgebende Vokalgruppe Schritt 1
"""
def test_find_key_vowel_group_and_rest():
    assert find_key_vowel_group_and_rest("") == ("", "")
"""

# Maßgebende Vokabelgruppe Schritt 2
"""def test_find_key_vowel_group_and_rest():
    # Einzelner Vokal
    assert find_key_vowel_group_and_rest("Katze") == ("a", "tze")"""

# Maßgebende Vokalgruppe Schritt 3
"""def test_find_key_vowel_group_and_rest():
    # Einzelner Vokal
    assert find_key_vowel_group_and_rest("Katze") == ("a", "tze")
    # Eine Vokalgruppe
    assert find_key_vowel_group_and_rest("Baum") == ("au", "m")"""

# Maßgebende Vokalgruppe Schritt 4:
"""def test_find_key_vowel_group_and_rest():
    # einfacher Fall: einzelner Vokal
    assert find_key_vowel_group_and_rest("Hund") == ("u", "nd") -> Geändert 
    # einfacher Fall: eine Vokalgruppe
    assert find_key_vowel_group_and_rest("Baum") == ("au", "m")
    mehrere Vokalgruppen -> hier soll erst einmal die LETZTE Vokalgruppe zurückgegeben werden
    # Taifun: Vokalgruppen = ["ai", "u"] -> letzte = "u", Rest = "n"
    assert find_key_vowel_group_and_rest("Taifun") == ("u", "n")"""

# Maßgebende Vokalgruppe Schritt 5:
"""def test_find_key_vowel_group_and_rest():
    # einfacher Fall: einzelner Vokal
    assert find_key_vowel_group_and_rest("Hund") == ("u", "nd") #-> Geändert
    # einfacher Fall: eine Vokalgruppe
    assert find_key_vowel_group_and_rest("Baum") == ("au", "m")
    mehrere Vokalgruppen -> hier soll die VORLETZTE Vokalgruppe zurückgegeben werden
    assert find_key_vowel_group_and_rest("Taifun") == ("ai", "fun")
    assert find_key_vowel_group_and_rest("Banane") == ("a", "ne")"""

# Maßgebende Vokalgruppe Schritt 6
"""def test_find_key_vowel_group_and_rest():
    # Einzelner Vokal
    assert find_key_vowel_group_and_rest("Katze") == ("a", "tze")
    # Eine Vokalgruppe
    assert find_key_vowel_group_and_rest("Baum") == ("au", "m")
    # Mehrere Vokalgruppen → vorletzte Vokalgruppe
    assert find_key_vowel_group_and_rest("Taifun") == ("ai", "fun")
    assert find_key_vowel_group_and_rest("Banane") == ("a", "ne")
    # Beispiel erfüllt Regel 2:
    assert find_key_vowel_group_and_rest("Traum") == ("au", "m")  # "aum" = 3 Buchstaben, Wort = 5, 3 >= 2.5
    # Beispiel verletzt Regel 2:
    assert find_key_vowel_group_and_rest("Informatik") == ("", "Informatik")"""

# Key Value Map Schritt 1
"""def test_map_words_by_key_vowel_group_empty():
    # Leer, soll noch fehlschlagen, bevor Funktion implementiert ist
    assert map_words_by_key_vowel_group([]) == {}"""

# Key Value Map Schritt 2
"""def test_map_words_by_key_vowel_group():
    words = ["Baum", "Traum", "Haus"]
    result = map_words_by_key_vowel_group(words)
    assert ("au", "m") in result
    assert set(result[("au", "m")]) == {"Baum", "Traum"}
    assert ("au", "s") in result
    assert result[("au", "s")] == ["Haus"]"""

# find pairs schritt 1
"""def test_find_matching_pairs_empty():
    assert find_matching_pairs([]) == []"""

# find pairs Schritt 2
"""def test_find_matching_pairs_basic():
    words = ["Baum", "Traum", "Haus"]
    pairs = find_matching_pairs(words)
    # "Baum" und "Traum" teilen ("au","m") → passen zusammen
    assert ("Baum", "Traum") in pairs or ("Traum", "Baum") in pairs
    # "Haus" hat ("au","s") → keine Paare mit anderen
    assert all("Haus" not in pair for pair in pairs)"""

# find pairs Schritt 3
def test_find_matching_pairs_suffix_rule():
    words = ["Kaufen", "Verkaufen", "Baum", "Traum"]
    pairs = find_matching_pairs(words)
    # "Kaufen" endet in "Verkaufen" → darf nicht als Paar auftauchen
    assert not any(("Kaufen" in pair and "Verkaufen" in pair) for pair in pairs)
    # "Baum" und "Traum" sind korrektes Paar
    assert ("Baum", "Traum") in pairs or ("Traum", "Baum") in pairs
