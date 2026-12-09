#!/usr/bin/env python3
"""Minimal solver and verifier for ProofOfSolve Free Puzzle #5 (Orange Beach, Alabama).

Archived/completed puzzle (solved 2026-11-17T08:10:18.912Z, winner: schum-io,
payout txid 66844d19a18392abdb9d64546619aed23db1d517547cdf0df8046a8c5257b10e).
Source APIs:
  - https://proofofsolve.com/puzzles.json (id: "puzzle-5", number: 5)
  - https://proofofsolve.com/api/puzzle?id=puzzle-5
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from utils.bip39_verify import load_wordlist, verify_bip39_checksum, verify_commitment, word_index

PUZZLE_ID = "puzzle-5"
PUBLISHED_FINGERPRINT = "1c5fd6bd7a8818257aa9b1ce5865d4be60fee022e1bc7302a7c7648da534df42"
PUBLISHED_SALT = "9png-be4w-3r6n-fbtv-kf29-cwhd"
PUBLISHED_ANSWER = "cotton ship wine bread coffee lion black candy blue palm wheel hospital"

POLYBIUS_GRID = "ABCDEFGHIKLMNOPQRSTUVWXYZ"


def vigenere_decrypt(ct: str, key: str) -> str:
    k = [ord(c) - 65 for c in key.upper() if c.isalpha()]
    return "".join(chr((ord(c) - 65 - k[i % len(k)]) % 26 + 65) for i, c in enumerate(ct.upper()))


def decode_double_locked_chain(codes: list[str], base_key: str) -> list[str]:
    """First code uses base_key; each subsequent code is Vigenere-locked twice
    (with base_key AND the previous decrypted word)."""
    out = [vigenere_decrypt(codes[0], base_key)]
    for code in codes[1:]:
        out.append(vigenere_decrypt(vigenere_decrypt(code, base_key), out[-1]))
    return out


def decode_bip39_initials(ciphertext: str) -> str:
    wordlist, _ = load_wordlist()
    words = []
    for group in ciphertext.split("/"):
        letters = [wordlist[int(tok) - 1][0].upper() for tok in group.strip().split()]
        words.append("".join(letters))
    return " ".join(words)


def decode_polybius(ciphertext: str) -> str:
    words = []
    for group in ciphertext.split("/"):
        chars = []
        for tok in group.strip().split():
            r, c = int(tok[0]) - 1, int(tok[1]) - 1
            chars.append(POLYBIUS_GRID[r * 5 + c])
        words.append("".join(chars))
    return " ".join(words)


def main() -> int:
    c2_text = decode_bip39_initials(
        "887 11 1035 742 / 1269 653 / 1807 890 903 1757 / 1740 931 1809 1627 / "
        "1870 1237 / 1881 876 618 / 1452 904 765 860 1827 / 1253 707 / 15 / "
        "1281 1244 1264 1024 / 55 1839 / 20 / 343 1252 1185 518 1232 / "
        "223 1911 921 1049 543 926 1197 759"
    )
    assert c2_text == "HALF OF THIS SITS TO THE RIGHT OF A POOL AT A CONDO BUILDING"

    lane1 = decode_double_locked_chain(
        ["ESRBEGTRS", "TSEAETXCDZ", "XIQUEXCXZYGD"], "TORGATLEMONSPIDER"
    )
    lane2 = decode_double_locked_chain(
        ["CWJQMGUEE", "VDNHYUGIXKK", "BVRTLLOOKY"], "ZORBITCANDLEHAMMER"
    )
    assert lane1 == ["LEAVENING", "PANZANELLA", "PUMPERNICKEL"]
    assert lane2 == ["DISPENSER", "THERMOMETER", "JAWBREAKER"]

    c10_text = decode_polybius(
        "24 / 52 11 43 / 33 34 44 / 33 11 44 24 51 15 / 44 34 / 44 23 15 / "
        "11 42 15 11 / 12 15 21 34 42 15 / 44 23 15 / 12 15 43 44 / "
        "52 15 43 44 15 42 33 / 35 42 15 32 24 15 42 / 52 11 43 / "
        "12 45 24 31 44 / 24 33 / 44 52 15 33 44 54 / 43 24 53 44 15 15 33 / "
        "44 34 / 44 52 15 33 44 54 / 43 15 51 15 33 44 15 15 33 / 12 45 44 / "
        "33 34 52 / 24 / 11 32"
    )
    assert c10_text == (
        "I WAS NOT NATIVE TO THE AREA BEFORE THE BEST WESTERN PREMIER WAS BUILT "
        "IN TWENTY SIXTEEN TO TWENTY SEVENTEEN BUT NOW I AM"
    )

    solved = [
        (1, "cotton", "Audio clue: restaurant with adjacent boat launch of the same name (Cotton's)"),
        (2, "ship", f"BIP39 1-based initials -> '{c2_text}'"),
        (3, "wine", "Locked SV clue (spectrogram key 'PINKSHELL'): red sign across from Big Mike's"),
        (4, "bread", f"Double-locked Vigenere Lane 1 -> {lane1}"),
        (5, "coffee", "Audio tones clue: first store entering large cluster of stores"),
        (6, "lion", "SV clue: lion statue standing in front of the Safari Club"),
        (7, "black", "Sheet-music clue: color of car in front of salad store in April 2022"),
        (8, "candy", f"Double-locked Vigenere Lane 2 -> {lane2}"),
        (9, "blue", "SV clue (May 2024): shirt color of man walking into Walgreens"),
        (10, "palm", f"Polybius -> '{c10_text}' (palm trees planted at Best Western Premier)"),
        (11, "wheel", "Locked SV clue (key 'TRAILERLIFTPARTS'): Ferris wheel at The Wharf"),
        (12, "hospital", "Locked SV clue (key 'FOURTHOUSANDANDTWOTHOUSANDTWOHUNDREDFIFTYSQFT'): building sharing lot with airport"),
    ]

    words = [w for _, w, _ in solved]
    reconstructed = " ".join(words)

    print("ProofOfSolve Free Puzzle #5 · Orange Beach, Alabama (id: puzzle-5)")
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
