# Daten einlesen Schritt 1
"""
def read_words_from_file(filename):
    # Noch keine Implementierung, nur Platzhalter
    return []
"""
from itertools import combinations

# Daten einlesen Schritt 2
"""
def read_words_from_file(filename):
    with open(filename, "r", encoding="utf-8") as f:
        words = [line.strip() for line in f if line.strip()]
    return words
"""

# Maßgebende Vokalgruppe Schritt 1
"""
def find_key_vowel_group_and_rest(word):
    return "", ""
"""

# Maßgebende Vokabelgruppe Schritt 2
"""def find_key_vowel_group_and_rest(word):
    vowels = "aeiouäöüAEIOUÄÖÜ"
    for i, ch in enumerate(word):
        if ch in vowels:
            return ch, word[i+1:]
    return "", """""

# Maßgebende Vokalgruppe Schritt 3
"""def find_key_vowel_group_and_rest(word):
    vowels = "aeiouäöüAEIOUÄÖÜ"
    in_group = False
    group = ""
    for i, ch in enumerate(word):
        if ch in vowels:
            group += ch
            in_group = True
        elif in_group:
            # erste Nicht-Vokal nach der Gruppe -> fertig
            rest = word[i:]
            return group, rest
    if group:
        return group, ""
    return "", """""

# Maßgebende Vokalgruppe Schritt 4
"""def find_key_vowel_group_and_rest(word):

    vowels = "aeiouäöü"
    word_lower = word.lower()

    groups = []        # Liste der Vokalgruppen (als lowercase)
    positions = []     # Startposition jeder Vokalgruppe in originalem Wortindex

    in_group = False
    group = ""
    start_pos = None

    for i, ch in enumerate(word_lower):
        if ch in vowels:
            if not in_group:
                # neuer Beginn einer Vokalgruppe
                start_pos = i
                group = ch
                in_group = True
            else:
                # Fortsetzung der aktuellen Vokalgruppe
                group += ch
        else:
            if in_group:
                # Ende der aktuellen Vokalgruppe
                groups.append(group)
                positions.append(start_pos)
                group = ""
                in_group = False

    # Falls Wort mit einer Vokalgruppe endet, noch hinzufügen
    if in_group:
        groups.append(group)
        positions.append(start_pos)

    if not groups:
        return "", ""   # kein Vokal im Wort

    # Für diesen Schritt: LETZTE Vokalgruppe auswählen
    key_group = groups[-1]
    start_index = positions[-1]

    rest = word[start_index + len(key_group):]
    return key_group, rest"""

# Maßgebende Vokalgruppe Schritt 5
"""def find_key_vowel_group_and_rest(word):
    vowels = "aeiouäöü"
    word_lower = word.lower()

    groups = []        # Liste der Vokalgruppen
    positions = []     # Startpositionen der Gruppen

    in_group = False
    group = ""
    start_pos = None

    for i, ch in enumerate(word_lower):
        if ch in vowels:
            if not in_group:
                start_pos = i
                group = ch
                in_group = True
            else:
                group += ch
        else:
            if in_group:
                groups.append(group)
                positions.append(start_pos)
                in_group = False
                group = ""

    if in_group:
        groups.append(group)
        positions.append(start_pos)

    if not groups:
        return "", ""

    # Entscheide welche Vokalgruppe zurückgegeben wird:
    if len(groups) == 1:
        # Nur eine Vokalgruppe → diese nehmen
        index = 0
    else:
        # Mehrere → vorletzte
        index = len(groups) - 2

    key_group = groups[index]
    start_index = positions[index]

    rest = word[start_index + len(key_group):]
    return key_group, rest"""

"""def find_key_vowel_group_and_rest(word):
    vowels = "aeiouäöü"
    word_lower = word.lower()

    groups = []
    positions = []

    in_group = False
    group = ""
    start_pos = None

    for i, ch in enumerate(word_lower):
        if ch in vowels:
            if not in_group:
                start_pos = i
                group = ch
                in_group = True
            else:
                group += ch
        else:
            if in_group:
                groups.append(group)
                positions.append(start_pos)
                in_group = False
                group = ""

    if in_group:
        groups.append(group)
        positions.append(start_pos)

    if not groups:
        return "", word

    if len(groups) == 1:
        index = 0
    else:
        index = len(groups) - 2

    key_group = groups[index]
    start_index = positions[index]

    rest = word[start_index + len(key_group):]

    # Regel 2 prüfen:
    # Länge von maßgeblicher Vokalgruppe + Rest muss mindestens Hälfte des Wortes sein
    if len(key_group) + len(rest) < len(word) / 2:
        return "", word

    return key_group, rest"""

# Key Value Map Schritt 1
"""def map_words_by_key_vowel_group(words):
    return {}"""

# Key Value Map Schritt 2
def find_key_vowel_group_and_rest(word):
    vowels = "aeiouäöü"
    word_lower = word.lower()

    groups = []
    positions = []

    in_group = False
    group = ""
    start_pos = None

    for i, ch in enumerate(word_lower):
        if ch in vowels:
            if not in_group:
                start_pos = i
                group = ch
                in_group = True
            else:
                group += ch
        else:
            if in_group:
                groups.append(group)
                positions.append(start_pos)
                in_group = False
                group = ""

    if in_group:
        groups.append(group)
        positions.append(start_pos)

    if not groups:
        return "", word

    if len(groups) == 1:
        index = 0
    else:
        index = len(groups) - 2

    key_group = groups[index]
    start_index = positions[index]

    rest = word[start_index + len(key_group):]

    if len(key_group) + len(rest) < len(word) / 2:
        return "", word

    return key_group, rest


def map_words_by_key_vowel_group(words):
    result = {}

    for word in words:
        key_group, rest = find_key_vowel_group_and_rest(word)
        if key_group == "":
            # Wort erfüllt Regel 2 nicht oder keine Vokalgruppe gefunden
            continue

        key = (key_group, rest)
        if key not in result:
            result[key] = []
        result[key].append(word)

    return result

# find pairs Schritt 1
"""def find_matching_pairs(words):
    return []"""

# find pairs Schritt 2
"""def find_matching_pairs(words):
    grouped = map_words_by_key_vowel_group(words)
    pairs = []

    for word_list in grouped.values():
        if len(word_list) < 2:
            continue
        # Alle 2er-Kombinationen bilden
        for w1, w2 in combinations(word_list, 2):
            pairs.append(tuple(sorted((w1, w2))))

    return pairs"""

# find pairs schritt 3
"""def find_matching_pairs(words):
    grouped = map_words_by_key_vowel_group(words)
    pairs = []

    for word_list in grouped.values():
        if len(word_list) < 2:
            continue
        for w1, w2 in combinations(word_list, 2):
            # Regel 3: Keines darf Suffix des anderen sein
            if w1.endswith(w2) or w2.endswith(w1):
                continue
            pairs.append(tuple(sorted((w1, w2))))

    return pairs""" #fehler -> Suffix

# find pair schritt 4
"""def find_matching_pairs(words):
    grouped = map_words_by_key_vowel_group(words)
    pairs_set = set()

    for word_list in grouped.values():
        if len(word_list) < 2:
            continue
        for w1, w2 in combinations(word_list, 2):
            # Prüfen: keines der Wörter darf ein komplettes Suffix des anderen sein
            if (w1 != w2) and (w1.endswith(w2) or w2.endswith(w1)):
                continue
            pair = tuple(sorted((w1, w2)))
            pairs_set.add(pair)

    return sorted(pairs_set)"""

def find_matching_pairs(words):
    grouped = map_words_by_key_vowel_group(words)
    pairs_set = set()

    for word_list in grouped.values():
        if len(word_list) < 2:
            continue
        for w1, w2 in combinations(word_list, 2):
            if (w1.lower() != w2.lower()) and (w1.lower().endswith(w2.lower()) or w2.lower().endswith(w1.lower())):
                continue
            pair = tuple(sorted((w1, w2)))
            pairs_set.add(pair)

    return sorted(pairs_set)