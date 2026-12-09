#!/usr/bin/env python3
"""Minimal solver and verifier for ProofOfSolve Free Puzzle #1 (Meridian, Mississippi).

Archived/completed puzzle (solved 2026-10-25T11:31:51.802Z, winner: trittic,
payout txid b41c387d8b8f3e331e96fd1dcbed24af426e6ea6dba12138d52483304c41407a).
Source APIs:
  - https://proofofsolve.com/puzzles.json (id: "meridian", number: 1)
  - https://proofofsolve.com/api/puzzle?id=meridian
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from utils.bip39_verify import verify_bip39_checksum, verify_commitment, word_index

PUZZLE_ID = "meridian"
PUBLISHED_FINGERPRINT = "f5398c3db138e13a56cbff7bd697aa6031f249d345e48bb95059bb534e7559ef"
PUBLISHED_SALT = "cqjn-4r9u-zbf2-msmx-tt36-7qgp"
PUBLISHED_ANSWER = "rich hill palm slide waste antique head horse flag pool eagle track"


def main() -> int:
    solved = [
        (1, "rich", "SV clue (2457 Highland Ave, May 2013 historical Street View): former resident surname sign"),
        (2, "hill", "SV clue: street name of former bowling alley in Meridian"),
        (3, "palm", "SV clue (Mar 2014): former VCR rental/mini-golf renamed with pink sign before Burger King"),
        (4, "slide", "SV clue (Toomsuba KOA): summer water slide ride"),
        (5, "waste", "SV clue (4011 35th Ave): green dumpster/container in driveway ('WASTE')"),
        (6, "antique", "SV clue (Highland Park): 1909 Dentzel carousel animals -> 'antique'"),
        (7, "head", "SV clue (Jul 2016): downtown hair/barber shop across from post office"),
        (8, "horse", "SV clue (Bonita Lakes Park): horse statue overlooking the water"),
        (9, "flag", "SV clue (Old Highway 80): lone flagpole overlooking cemetery"),
        (10, "pool", "SV clue (Highland Ave): partially buried swimming pool on odd-shaped lot"),
        (11, "eagle", "SV clue (Highland Park): abandoned athletic field emblem ('eagle')"),
        (12, "track", "Riddle: Meridian railroads started in the 1860s -> railroad 'track'"),
    ]

    words = [w for _, w, _ in solved]
    reconstructed = " ".join(words)

    print("ProofOfSolve Free Puzzle #1 · Meridian, Mississippi (id: meridian)")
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
