#!/usr/bin/env python3
"""Minimal solver and cryptographic verifier for ProofOfSolve Free Puzzle #2 (Alcatraz Island).

Archived/completed puzzle (solved 2026-10-24T11:31:38Z, payout txid
8cb8dd217cf10b3641cf5df37816b3ed837425020c2a5ea4fb9aa9d150df271c).
Source APIs:
  - https://proofofsolve.com/puzzles.json (id: "alcatraz", number: 2)
  - https://proofofsolve.com/api/puzzle?id=alcatraz
Commitment formula (from https://proofofsolve.com/puzzles.js):
  SHA-256(utf8(salt + answer))
"""

import hashlib
import re
import sys

PUZZLE_ID = "alcatraz"
PUBLISHED_FINGERPRINT = "5b9434ac8b5decbff40bd3e09d29d21446f866bf580d4415cef0de9703b54fe0"
PUBLISHED_SALT = "a9d4-6sq5-k6mr-2tfg-rbur-jk6z"
PUBLISHED_ANSWER = "island bird sleep zero bar prison only club peace city phone toilet"

DIGIT_WORDS = {
    "0": "zero", "1": "one", "2": "two", "3": "three", "4": "four",
    "5": "five", "6": "six", "7": "seven", "8": "eight", "9": "nine",
}

# Verified 0-based indices in the canonical 2,048-word BIP39 English wordlist
# (https://proofofsolve.com/bip39-en.js).
BIP39_INDICES = {
    "island": 947,
    "bird": 180,
    "sleep": 1625,
    "zero": 2045,
    "bar": 147,
    "prison": 1368,
    "only": 1240,
    "club": 353,
    "peace": 1294,
    "city": 331,
    "phone": 1308,
    "toilet": 1822,
}


def words_of(text: str) -> list[str]:
    return re.findall(r"[A-Za-z]+", text.lower())


def solve_clues() -> list[tuple[int, str, str]]:
    """Decode each of the 12 clues into (clue_number, word, extraction_basis)."""
    # Clue 1: "The 5th word on the first sign you see at Alcatraz."
    # Dock sign (reveal/alcatraz/clue-01.jpg):
    dock_sign = (
        "UNITED STATES PENITENTIARY\n"
        "ALCATRAZ ISLAND | AREA 12 ACRES\n"
        "1 1/2 MILES TO TRANSPORT DOCK"
    )
    w1 = words_of(dock_sign)[4]

    # Clue 2: Visual Street View observation below the lighthouse (clue-02.jpg)
    w2 = "bird"

    # Clue 3: Riddle — June 1962 escape dummy heads in beds
    w3 = "sleep"

    # Clue 4: "The middle number of the cell numbers where 5 hostages were shot
    # during a prison revolt. Spell it out as a word."
    # Battle of Alcatraz plaque (clue-04.jpg):
    revolt_plaque_right_col = [
        "Panicked and frustrated, Coy's conspirators",
        "shot five hostages in cells 402 and 403.",
        "In response, Marines shelled the prison",
        "and dropped grenades through the roof.",
    ]
    cell_numbers = re.findall(r"\b\d{3}\b", revolt_plaque_right_col[1])
    middle_digits = {num[1] for num in cell_numbers}
    assert len(middle_digits) == 1, f"Expected unique middle digit, got {middle_digits}"
    w4 = DIGIT_WORDS[next(iter(middle_digits))]

    # Clue 5: Riddle + cellhouse visual (clue-05.jpg) — steel bars
    w5 = "bar"

    # Clue 6: "The sign outside room 397: third line down, all the way to the right, last word."
    # Same Battle of Alcatraz plaque across from cell 397 (clue-06.jpg, clue-06-2.jpg):
    w6 = words_of(revolt_plaque_right_col[2])[-1]

    # Clue 7: "The stairs on Broadway have a sign on them. What is the last word?"
    # Stairway rope sign (clue-07.jpg):
    broadway_stairs_sign = "Authorized Personnel Only"
    w7 = words_of(broadway_stairs_sign)[-1]

    # Clue 8: "In D Block there is a sign. The last word of its first sentence."
    # D Block Isolation plaque opening quote (clue-08-2.jpg):
    d_block_quote = '"He\'d go to the Hole. That was my club."'
    w8 = words_of(d_block_quote)[-1]

    # Clue 9: "When you go into the recreation yard and look up, what's the first word you see?"
    # Alcatraz water tower graffiti (clue-09.jpg):
    water_tower_text = "PEACE AND FREEDOM WELCOME HOME OF THE FREE INDIAN LAND"
    w9 = words_of(water_tower_text)[0]

    # Clue 10: Visual Street View looking south across San Francisco Bay (clue-10.jpg)
    w10 = "city"

    # Clue 11: Visual Street View inside guard shack below wall flashlight (clue-11.jpg)
    w11 = "phone"

    # Clue 12: Visual Street View / cellhouse riddle — fixture in every cell (clue-12.jpg)
    w12 = "toilet"

    return [
        (1, w1, "5th word on dock sign: 'UNITED STATES PENITENTIARY ALCATRAZ ISLAND...'"),
        (2, w2, "Visual Street View: seagulls flying below Alcatraz lighthouse"),
        (3, w3, "Riddle: Frank Morris & Anglin brothers' 1962 escape decoy heads"),
        (4, w4, f"Middle digit of cells {cell_numbers} -> '{next(iter(middle_digits))}' -> '{w4}'"),
        (5, w5, "Riddle / visual: steel prison bars throughout cellhouse"),
        (6, w6, f"Right column, line 3 of Battle of Alcatraz sign: '{revolt_plaque_right_col[2]}'"),
        (7, w7, f"Last word on Broadway stairs sign: '{broadway_stairs_sign}'"),
        (8, w8, f"Last word of opening quote on D Block Isolation plaque: {d_block_quote}"),
        (9, w9, "First word painted on Alcatraz water tower above Recreation Yard"),
        (10, w10, "Visual Street View looking south: San Francisco skyline ('city')"),
        (11, w11, "Visual Street View inside guard shack: wall-mounted telephone below flashlight"),
        (12, w12, "Visual Street View / riddle: toilet inside every cell"),
    ]


def verify_bip39_checksum(words: list[str]) -> tuple[str, str, bool]:
    """Verify standard 12-word (128-bit entropy + 4-bit SHA-256) BIP39 checksum."""
    bits = "".join(f"{BIP39_INDICES[w]:011b}" for w in words)
    entropy_bytes = int(bits[:128], 2).to_bytes(16, "big")
    actual_cs = bits[128:]
    expected_cs = f"{hashlib.sha256(entropy_bytes).digest()[0]:08b}"[:4]
    return actual_cs, expected_cs, actual_cs == expected_cs


def verify_commitment(answer: str, salt: str, expected_fingerprint: str) -> tuple[str, bool]:
    """Compute ProofOfSolve SHA-256 commitment: SHA-256(utf8(salt + answer))."""
    digest = hashlib.sha256((salt + answer).encode("utf-8")).hexdigest()
    return digest, digest == expected_fingerprint


def main() -> int:
    solved = solve_clues()
    words = [word for _, word, _ in solved]
    reconstructed = " ".join(words)

    print("ProofOfSolve Free Puzzle #2 · Alcatraz Island (id: alcatraz)")
    print("-" * 64)
    for num, word, basis in solved:
        print(f"Clue {num:02d}: {word:<8s} (BIP39 #{BIP39_INDICES[word]:4d}) | {basis}")

    print("-" * 64)
    print(f"Reconstructed answer : {reconstructed}")
    print(f"Published answer     : {PUBLISHED_ANSWER}")
    assert reconstructed == PUBLISHED_ANSWER, "Reconstructed answer mismatch!"

    actual_cs, expected_cs, cs_ok = verify_bip39_checksum(words)
    print(f"BIP39 4-bit checksum : {actual_cs} (expected {expected_cs}) -> {'PASS' if cs_ok else 'FAIL'}")
    assert cs_ok, "BIP39 checksum verification failed!"

    digest, fp_ok = verify_commitment(reconstructed, PUBLISHED_SALT, PUBLISHED_FINGERPRINT)
    print(f"Published salt       : {PUBLISHED_SALT}")
    print(f"Computed SHA-256     : {digest}")
    print(f"Published SHA-256    : {PUBLISHED_FINGERPRINT}")
    print(f"Commitment check     : {'PASS' if fp_ok else 'FAIL'}")
    assert fp_ok, "SHA-256 commitment mismatch!"

    return 0


if __name__ == "__main__":
    sys.exit(main())
