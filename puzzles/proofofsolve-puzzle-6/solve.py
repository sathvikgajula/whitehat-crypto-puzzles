#!/usr/bin/env python3
"""Minimal solver and verifier for ProofOfSolve Free Puzzle #6 (Boston, Massachusetts).

Archived/completed puzzle (solved 2026-12-02T11:13:54.272Z, winner: wog00,
payout txid 9535d8e71402f229d7ec458afe3610ccaa6f5509caf6a0d2657147123e7817ec).
Source APIs:
  - https://proofofsolve.com/puzzles.json (id: "puzzle-6", number: 6)
  - https://proofofsolve.com/api/puzzle?id=puzzle-6
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from utils.bip39_verify import load_wordlist, verify_bip39_checksum, verify_commitment, word_index

PUZZLE_ID = "puzzle-6"
PUBLISHED_FINGERPRINT = "6696ec098a09b0541bcb091fafd5f903b7ea6cb70e77e60f706b5293740e2f26"
PUBLISHED_SALT = "xjzk-jfgv-bp7g-y2dq-v2zm-udyd"
PUBLISHED_ANSWER = "meat window three island wing elevator green black blue muffin dog garden"

POLYBIUS_GRID = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
BRAILLE_A_TO_Z = dict(zip("⠁⠃⠉⠙⠑⠋⠛⠓⠊⠚⠅⠇⠍⠝⠕⠏⠟⠗⠎⠞⠥⠧⠺⠭⠽⠵", "ABCDEFGHIJKLMNOPQRSTUVWXYZ"))

# Atomic numbers 1..26 mapped to lowercase chemical symbols (A=1 H .. Z=26 Fe)
ELEMENTS_1_TO_26 = [
    "h", "he", "li", "be", "b", "c", "n", "o", "f", "ne",
    "na", "mg", "al", "si", "p", "s", "cl", "ar", "k", "ca",
    "sc", "ti", "v", "cr", "mn", "fe",
]

# Standard melting points in degrees Celsius for Clue 2 element chain
MELTING_POINTS_C = {
    "yttrium": 1526,
    "zirconium": 1855,
    "hafnium": 2233,
    "terbium": 1356,
    "palladium": 1555,
    "lutetium": 1652,
    "boron": 2076,
    "gold": 1064,
    "holmium": 1461,
    "samarium": 1072,
}


def vigenere_decrypt(ct: str, key: str) -> str:
    k = [ord(c) - 65 for c in key.upper() if c.isalpha()]
    return "".join(chr((ord(c) - 65 - k[i % len(k)]) % 26 + 65) for i, c in enumerate(ct.upper()))


def decode_double_locked_chain(codes: list[str], base_key: str) -> list[str]:
    out = [vigenere_decrypt(codes[0], base_key)]
    for code in codes[1:]:
        out.append(vigenere_decrypt(vigenere_decrypt(code, base_key), out[-1]))
    return out


def atbash(text: str) -> str:
    return "".join(chr(155 - ord(c)) if "A" <= c <= "Z" else c for c in text.upper())


def decode_polybius(ciphertext: str) -> str:
    words = []
    for group in ciphertext.split("/"):
        chars = []
        for tok in group.strip().split():
            r, c = int(tok[0]) - 1, int(tok[1]) - 1
            chars.append(POLYBIUS_GRID[r * 5 + c])
        words.append("".join(chars))
    return " ".join(words)


def decode_bip39_initials(ciphertext: str) -> str:
    wordlist, _ = load_wordlist()
    words = []
    for group in ciphertext.split("/"):
        letters = [wordlist[int(tok) - 1][0].upper() for tok in group.strip().split()]
        words.append("".join(letters))
    return " ".join(words)


def decode_melting_point_key(element_names: list[str]) -> str:
    """First two digits of each element's melting point (°C) -> atomic number -> symbol."""
    symbols = []
    for name in element_names:
        atomic_no = int(str(MELTING_POINTS_C[name.lower()])[:2])
        symbols.append(ELEMENTS_1_TO_26[atomic_no - 1].upper())
    return "".join(symbols)


def verify_element_in_words(carrier_words: list[str], expected_plaintext: str) -> bool:
    """Verify each carrier word contains the chemical symbol for expected_plaintext[i] (A=1..Z=26)."""
    assert len(carrier_words) == len(expected_plaintext)
    for word, ch in zip(carrier_words, expected_plaintext.upper()):
        sym = ELEMENTS_1_TO_26[ord(ch) - 65]
        if sym not in word.lower():
            return False
    return True


def main() -> int:
    # Clues 1 & 5: Double-locked chained Vigenere daily hunt
    lane1 = decode_double_locked_chain(
        ["QVHXKVLHVY", "CJYQKYPSGY", "SJKLSVPQGOH"], "BETFINROCKETMUFFIN"
    )
    lane2 = decode_double_locked_chain(
        ["SIUUWTCG", "SQFYNHPY", "HZWFZQMKU"], "SADPILROCKETMUFFIN"
    )
    assert lane1 == ["PROSCIUTTO", "MORTADELLA", "FRANKFURTER"]
    assert lane2 == ["AIRFOILS", "AILERONS", "PRIMARIES"]

    # Clue 2: Melting-point first-2-digits -> atomic number -> element symbol key
    c2_elements = [
        "yttrium", "zirconium", "hafnium", "terbium", "palladium", "terbium",
        "lutetium", "zirconium", "boron", "gold", "holmium", "lutetium",
        "hafnium", "samarium",
    ]
    c2_key = decode_melting_point_key(c2_elements)
    assert c2_key == "PARTIALPALSARCANESISTINE"

    # Clue 7: Grade-1 Braille -> Atbash -> word-scrambled clue
    c7_braille = (
        "⠺⠇⠙⠍ ⠓⠧⠵⠓⠇⠍⠓ ⠓⠎⠵⠺⠧⠓ ⠛⠎⠧ ⠛⠎⠵⠛ ⠛⠎⠧ ⠞⠇ ⠭⠇⠕⠇⠊ ⠙⠗⠛⠎ ⠭⠎⠵⠍⠞⠗⠍⠞ "
        "⠋⠅ ⠧⠍⠛⠊⠵⠍⠭⠧ ⠛⠎⠧⠓⠧ ⠇⠥ ⠥⠵⠝⠇⠋⠓ ⠇⠥ ⠇⠍ ⠛⠎⠧ ⠛⠎⠗⠓ ⠝⠋⠓⠧⠋⠝⠓ ⠵⠕⠝⠇⠓⠛ ⠵⠍⠺ ⠙⠎⠵⠛⠓"
    )
    c7_atbash = atbash("".join(BRAILLE_A_TO_Z.get(ch, ch) for ch in c7_braille))
    assert c7_atbash == (
        "DOWN SEASONS SHADES THE THAT THE GO COLOR WITH CHANGING UP ENTRANCE "
        "THESE OF FAMOUS OF ON THE THIS MUSEUMS ALMOST AND WHATS"
    )

    # Clue 8: BIP39 1-based wordlist initials
    c8_text = decode_bip39_initials(
        "913 1214 / 74 1386 1498 949 1065 / 1874 1990 599 1179 1805 2043 / "
        "1846 1987 564 1016 1932 635 / 1223 1180 / 1936 104 1190 / "
        "1214 593 1626 1583 / 1691 1815 1439 622 590 1799 / 911 1210 / "
        "675 1466 1253 1191 1846 / 1219 666 / 741 562 1209 2029 103 2041 / "
        "1859 874 561 1421 563 / 2033 93 1603 / 10 / 215 1894 1630 / "
        "1253 1211 / 1874 869 585 / 1474 1245 105 520 / 1977 879 55 1806 / "
        "920 1565 / 1776 860 571 / 329 1241 1024 1217 1436 / 1266 673 / "
        "1832 835 556 / 409 88 1515 / 217 559 847 923 1214 507 / 947 1881"
    )
    assert c8_text == (
        "IN APRIL TWENTY TWELVE ON VAN NESS STREET IN FRONT OF FENWAY THERE WAS A BUS "
        "ON THE ROAD WHAT IS THE COLOR OF THE CAR BEHIND IT"
    )

    # Clue 10: Polybius -> Atbash -> word-scrambled clue
    c10_poly = decode_polybius(
        "43 42 23 / 45 24 31 33 / 22 12 25 51 / 22 43 51 42 24 / "
        "34 42 22 22 34 51 / 22 43 42 23 / 31 45 / 14 43 51 24 51 / "
        "55 53 24 31 23 23 / 42 22 23 / 24 42 52 51 / 14 42 32 52 31 14 / "
        "45 31 31 52 / 23 22 31 24 51 / 31 32 / 23 22 55 24 22 51 52 / "
        "22 43 42 23 / 25 55 21 34 / 23 51 24 15 51 23"
    )
    c10_atbash = atbash(c10_poly)
    assert c10_atbash == (
        "HIS FROM TYPE THEIR LITTLE THIS OF WHERE ACROSS ITS RIDE WINDOW "
        "FOOD STORE ON STARTED THIS PAUL SERVES"
    )

    # Clue 11: Hidden element symbols (A=1 H .. Z=26 Fe) in 20 carrier words
    c11_words = (
        "allies blasphemy access hassle blue estuary popularly psychic qualified "
        "legality spatial grip sigma awkward resident rabid bathroom federal "
        "orbital playback"
    ).split()
    c11_key = "COPPERRACCOONSNEEZES"
    assert verify_element_in_words(c11_words, c11_key)

    # Clue 12: Hidden element symbols (A=1 H .. Z=26 Fe) in 31 carrier words
    c12_words = (
        "derive eruption showing casket track prescribe partition forward past "
        "discuss classical disturbed think backward whiff tulip orchestra "
        "hammering part beard premise eight lunar canary hubby marking keeping "
        "caviar protect gliding personal"
    ).split()
    c12_plain = "WHATSURROUNDSRICHARDPARKERSROCK"
    assert verify_element_in_words(c12_words, c12_plain)

    solved = [
        (1, "meat", f"Double-locked Vigenere Lane 1 -> {lane1}"),
        (2, "window", f"Melting-point element chain -> '{c2_key}': 12 windows facing Boston Massacre site"),
        (3, "three", "Sheet-music clue: 3 umbrellas in front of French restaurant downtown (Sep 2022)"),
        (4, "island", "Audio tones clue: seen alone in the water from Robin Williams' bench in Public Garden"),
        (5, "wing", f"Double-locked Vigenere Lane 2 -> {lane2}"),
        (6, "elevator", "Audio tune clue: 'A very beautiful machine for a hardware store' (RH Boston)"),
        (7, "green", "Braille -> Atbash -> word unscramble: changing-season entrance shades at museum"),
        (8, "black", f"BIP39 1-based initials -> '{c8_text}'"),
        (9, "blue", "Spectrogram key 'WALTBLUEDOGGYSANDWHICH': color appearing twice on USS Constitution bow flags"),
        (10, "muffin", "Polybius -> Atbash -> word unscramble: window food store across from Old North Church"),
        (11, "dog", f"Element-symbol words -> '{c11_key}': banned-dog icon sign at Copp's Hill"),
        (12, "garden", f"Element-symbol words -> '{c12_plain}': garden surrounding Richard Parker's rock"),
    ]

    words = [w for _, w, _ in solved]
    reconstructed = " ".join(words)

    print("ProofOfSolve Free Puzzle #6 · Boston, Massachusetts (id: puzzle-6)")
    print("-" * 72)
    for num, word, basis in solved:
        print(f"Clue {num:02d}: {word:<10s} (BIP39 #{word_index(word):4d}) | {basis}")
    print("-" * 72)

    assert reconstructed == PUBLISHED_ANSWER
    act_cs, exp_cs, cs_ok = verify_bip39_checksum(words)
    assert cs_ok
    digest, fp_ok = verify_commitment(reconstructed, PUBLISHED_SALT, PUBLISHED_FINGERPRINT)
    assert fp_ok

    print(f"Answer           : {reconstructed}")
    print(f"BIP39 checksum   : {act_cs} (expected {exp_cs}) -> PASS")
    print(f"SHA-256 digest   : {digest} -> PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
