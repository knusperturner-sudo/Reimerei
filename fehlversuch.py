# from reimerei import find_matching_pairs

# Schritt 0
# def test_returns_empty_for_empty_list():
#    # Erster Test: leere Eingabe → leere Ausgabe
#    assert find_matching_pairs([]) == []

# Schritt 1
# def test_returns_empty_for_empty_list():
#    assert find_matching_pairs([]) == []

#def test_finds_simple_valid_pair():
#    words = ["Baum", "Traum"]
#    expected_pairs = [("Baum", "Traum")]
    # Wir akzeptieren die Reihenfolge, daher sortieren wir zur Prüfung
#    result = find_matching_pairs(words)
#    assert sorted(result) == sorted(expected_pairs)

# Schritt 0 - leere Funktion
#def find_matching_pairs(word):
#    return []

# Schritt 1
# def find_matching_pairs(words):
#    """
#    Erste Minimalimplementierung, die für ["Baum", "Traum"] funktioniert.
#    Sonst gibt sie eine leere Liste zurück.
#    """
#    if sorted(words) == ["Baum", "Traum"]:
#        return [("Baum", "Traum")]
#   return []