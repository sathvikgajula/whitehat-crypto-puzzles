#!/usr/bin/env python3
"""Minimal solver and verifier for ProofOfSolve Free Puzzle #3 (Mount Vernon, Virginia).

Archived/completed puzzle (solved 2026-10-31T17:00:02.284Z, winner: Nightsolver,
payout txid 728920e3007ab127496be3c568a04d7c7243fe4c754a54462bcd819e2301e317).
Source APIs:
  - https://proofofsolve.com/puzzles.json (id: "mount-vernon", number: 3)
  - https://proofofsolve.com/api/puzzle?id=mount-vernon
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from utils.bip39_verify import verify_bip39_checksum, verify_commitment, word_index

PUZZLE_ID = "mount-vernon"
PUBLISHED_FINGERPRINT = "d59268255545de753d9a4c00fb1bcdc7015e0b46fd337f5ba21a051ad89440a7"
PUBLISHED_SALT = "tq47-g89b-mtsm-mrzu-xrv7-uhsj"
PUBLISHED_ANSWER = "wall oval brick river vault pink dog corn august other arrow wheat"


def vigenere_decrypt(ct: str, key: str) -> str:
    k = [ord(c) - 65 for c in key.upper() if c.isalpha()]
    return "".join(chr((ord(c) - 65 - k[i % len(k)]) % 26 + 65) for i, c in enumerate(ct.upper()))


def decode_chained_vigenere(codes: list[str], first_key: str) -> list[str]:
    out: list[str] = []
    key = first_key
    for code in codes:
        pt = vigenere_decrypt(code, key)
        out.append(pt)
        key = pt
    return out


def main() -> int:
    # Clue 9: four chained Vigenere daily hunt codes starting with "MOUNTVERNON"
    c9_codes = "QAJRKJV RUCI CMEMQWG AIF".split()
    c9_chain = decode_chained_vigenere(c9_codes, "MOUNTVERNON")
    assert c9_chain == ["EMPEROR", "NINE", "PERIDOT", "LEO"]

    solved = [
        (1, "wall", "Locked SV clue (key 'Stained glass'): ha-ha/retaining wall behind the house rebuilt"),
        (2, "oval", "Locked SV clue (key 'Papa John\\'s'): oval bowling green lawn in front of main house"),
        (3, "brick", "SV clue: red brick enclosure surrounding George Washington's tomb"),
        (4, "river", "SV clue: Potomac River bordering Mount Vernon"),
        (5, "vault", "SV clue: original Old Vault burial site"),
        (6, "pink", "SV clue: pink-blossoming trees near the Old Vault"),
        (7, "dog", "SV clue: dog sitting on the Mount Vernon wharf looking at camera"),
        (8, "corn", "SV clue: corn crop grown at the Pioneer Farm"),
        (9, "august", f"Chained Vigenere (key 'MOUNTVERNON') -> {c9_chain} (Aug 2017 / Emperor Augustus, Peridot, Leo)"),
        (10, "other", "SV clue: first word on trail sign heading up through the woods"),
        (11, "arrow", "SV clue: Native American arrowheads found on the property"),
        (12, "wheat", "Locked SV clue (key 'Mount Vernon Capital Campaign'): wheat treading barn"),
    ]

    words = [w for _, w, _ in solved]
    reconstructed = " ".join(words)

    print("ProofOfSolve Free Puzzle #3 · Mount Vernon, Virginia (id: mount-vernon)")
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
