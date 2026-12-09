#!/usr/bin/env python3
"""Minimal solver and verifier for ProofOfSolve Free Puzzle #4 (Lafayette, Louisiana).

Archived/completed puzzle (solved 2026-11-07T15:47:32.016Z, winner: oncedegen,
payout txid 835fd988a61bf6ef75871e4cfcfe6982369796869a97a96747bc812d01392044).
Source APIs:
  - https://proofofsolve.com/puzzles.json (id: "puzzle-4", number: 4)
  - https://proofofsolve.com/api/puzzle?id=puzzle-4
  - https://proofofsolve.com/whitepaper.pdf (book cipher reference for Clue 9)
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from utils.bip39_verify import load_wordlist, verify_bip39_checksum, verify_commitment, word_index

PUZZLE_ID = "puzzle-4"
PUBLISHED_FINGERPRINT = "0acb960d15fe0b59e46e4e31c6f8aa749435b9f608b479dc313481ba1fa7a924"
PUBLISHED_SALT = "cqgx-jc5y-48kq-uaue-ufa6-dvc4"
PUBLISHED_ANSWER = "hockey arch hospital bike horse love chicken ranch shop pink property coin"

POLYBIUS_GRID = "ABCDEFGHIKLMNOPQRSTUVWXYZ"


def decode_polybius(ciphertext: str) -> str:
    words = []
    for group in ciphertext.split("/"):
        chars = []
        for tok in group.strip().split():
            r, c = int(tok[0]) - 1, int(tok[1]) - 1
            chars.append(POLYBIUS_GRID[r * 5 + c])
        words.append("".join(chars))
    return " ".join(words)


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


def decode_bip39_initials(ciphertext: str) -> str:
    wordlist, _ = load_wordlist()
    words = []
    for group in ciphertext.split("/"):
        letters = [wordlist[int(tok) - 1][0].upper() for tok in group.strip().split()]
        words.append("".join(letters))
    return " ".join(words)


def decode_a1z26(ciphertext: str) -> str:
    return " ".join(
        "".join(chr(int(tok) + 64) for tok in group.strip().split())
        for group in ciphertext.split("/")
    )


def decode_ascii_decimal(ciphertext: str) -> str:
    return " ".join(
        "".join(chr(int(tok)) for tok in group.strip().split())
        for group in ciphertext.split("/")
    )


def decode_whitepaper_book_cipher() -> str:
    """Verify Clue 9 book cipher against the exact visible lines of ProofOfSolve's whitepaper.pdf.

    Format: Page.Line.Word (whole word) or Page.Line.Word.Letter (single character),
    1-based on the visible typeset lines of https://proofofsolve.com/whitepaper.pdf.
    """
    visible_lines: dict[tuple[int, int], str] = {
        (1, 14): "redoing the proof-of-work. The longest chain not only serves as",
        (1, 22): "of what happened while they were gone.",
        (1, 28): "based model. Completely non-reversible transactions are not really",
        (2, 21): "previous transaction and the public key of the next owner and adding",
        (4, 10): "incrementing a nonce in the block until a value is found that gives the",
        (5, 21): "received, but save the other branch in case it becomes longer. The tie",
        (5, 22): "will be broken when the next proof-of-work is found and one branch",
        (5, 32): "that starts a new coin owned by the creator of the block. This adds an",
        (6, 11): "to transaction fees and be completely inflation free.",
        (6, 12): "The incentive may help encourage nodes to stay honest. If a",
        (6, 18): "combined, than to undermine the system and the validity of his own",
        (6, 32): "headers must be kept in memory.",
        (8, 9): "nodes for more independent security and quicker verification.",
        (8, 12): "be unwieldy to make a separate transaction for every cent in a",
        (8, 17): "payment, and one returning the change, if any, back to the sender.",
        (12, 20): "to record a public history of transactions that quickly becomes",
        (12, 21): "computationally impractical for an attacker to change if honest nodes",
        (12, 29): "acceptance of valid blocks by working on extending them and",
    }
    clue9 = (
        "1.22.2 / 4.10.9.4 1.14.5.6 5.21.8.4 5.32.6.5 / 6.11.1 / 5.22.2 / "
        "8.12.11 / 12.29.2.2 6.32.6.5 6.18.3.2 8.9.1.1 6.12.7.1 / 12.20.6 / "
        "8.17.12.6 12.21.7.6 2.21.3.3 1.28.5.5"
    )
    decoded_words = []
    for group in clue9.split("/"):
        pieces = []
        for tok in group.strip().split():
            nums = [int(x) for x in tok.split(".")]
            page, line_no, word_no = nums[0], nums[1], nums[2]
            raw_word = visible_lines[(page, line_no)].split()[word_no - 1]
            clean_word = re.sub(r"[^A-Za-z]", "", raw_word)
            pieces.append(clean_word[nums[3] - 1] if len(nums) == 4 else clean_word)
        decoded_words.append("".join(pieces).upper())
    return " ".join(decoded_words)


def main() -> int:
    # Programmatically decode every ciphered clue
    c3_text = decode_polybius(
        "11 33 / 15 32 35 44 54 / 31 34 44 / 33 34 52 / 43 24 44 43 / 34 33 / "
        "31 11 33 14 42 54 / 43 44 42 15 15 44 / 52 23 11 44 / 45 43 15 14 / "
        "44 34 / 12 15 / 44 23 15 42 15"
    )
    assert c3_text == "AN EMPTY LOT NOW SITS ON LANDRY STREET WHAT USED TO BE THERE"

    hunt_key = "YOURINNERSTRENGTH"
    lane1 = decode_chained_vigenere(["MQNFJRE", "HKVYMIU", "YTCWTRJH"], hunt_key)
    lane2 = decode_chained_vigenere(["UBR", "PPPEQDU", "CTSLZ"], hunt_key[::-1])
    assert lane1 == ["OCTOBER", "TICKLED", "FLAMINGO"]
    assert lane2 == ["NIL", "CHERISH", "AMOUR"]

    c8_text = decode_bip39_initials(
        "117 / 1474 898 345 895 / 391 1257 1117 1111 1894 1183 946 1803 2041 / "
        "2026 927 1830 860 930 1209 / 1879 880 567 / "
        "315 1244 1158 1082 1916 1192 918 1793 2039"
    )
    assert c8_text == "A RICH COMMUNITY WITHIN THE COMMUNITY"

    c9_text = decode_whitepaper_book_cipher()
    assert c9_text == "WHAT USED TO BE IN FRONT OF REDS"

    c11_text = decode_a1z26(
        "1 / 19 9 7 14 / 9 14 / 6 18 15 14 20 / 15 6 / 1 14 / "
        "1 16 1 18 20 13 5 14 20 / 2 21 9 12 4 9 14 7 / 15 14 / "
        "18 9 13 / 18 15 1 4 / 19 5 3 15 14 4 / 23 15 18 4"
    )
    assert c11_text == "A SIGN IN FRONT OF AN APARTMENT BUILDING ON RIM ROAD SECOND WORD"

    c12_text = decode_ascii_decimal(
        "89 69 76 76 79 87 / 65 78 68 / 82 69 68 / 83 73 71 78 / "
        "70 73 82 83 84 / 87 79 82 68 / 66 69 72 73 78 68 / 84 72 69 / "
        "79 76 68 / 77 82 / 71 65 84 84 73 83 / 79 78 / 84 72 69 / "
        "84 72 82 85 87 65 89"
    )
    assert c12_text == "YELLOW AND RED SIGN FIRST WORD BEHIND THE OLD MR GATTIS ON THE THRUWAY"

    solved = [
        (1, "hockey", "Locked SV clue (key 'Classic Golden Pecans'): 11,800 watched Louisiana IceGators at Cajundome"),
        (2, "arch", "SV clue: two arches across from former campus pizza place"),
        (3, "hospital", f"Polybius -> '{c3_text}' (former hospital on Landry St)"),
        (4, "bike", "SV clue: white ghost bike memorial in Lafayette"),
        (5, "horse", "Locked SV clue (key 'Still Pop In During Lent'): Moncus Park was formerly a horse farm"),
        (6, "love", f"Chained Vigenere Lane 2 (reversed key) -> {lane2}"),
        (7, "chicken", "Locked SV clue (key 'Super Sale'): Anthony Bourdain's Lafayette favorite (Popeyes/chicken spot)"),
        (8, "ranch", f"BIP39 1-based initials -> '{c8_text}'"),
        (9, "shop", f"Bitcoin whitepaper book cipher -> '{c9_text}' (Shop Rite at 220 Doucet Rd)"),
        (10, "pink", f"Chained Vigenere Lane 1 (key '{hunt_key}') -> {lane1}"),
        (11, "property", f"A1Z26 -> '{c11_text}'"),
        (12, "coin", f"ASCII decimal -> '{c12_text}'"),
    ]

    words = [w for _, w, _ in solved]
    reconstructed = " ".join(words)

    print("ProofOfSolve Free Puzzle #4 · Lafayette, Louisiana (id: puzzle-4)")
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
