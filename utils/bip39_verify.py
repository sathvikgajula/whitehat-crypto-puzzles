#!/usr/bin/env python3
"""Minimal BIP39 wordlist, checksum, commitment, and missing-word filter helpers.

Standard library only. Strictly for BIP39 specification conformance and archived
SHA-256 commitment verification (never derives wallet keys or addresses).
"""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Iterator

WORDLIST_PATH = Path(__file__).resolve().parent / "bip39-en.txt"
# Canonical SHA-256 of the official 2,048-word BIP39 English wordlist (LF-terminated)
WORDLIST_SHA256 = "2f5eed53a4727b4bf8880d8f3f199efc90e58503646d9ff8eff3a2ed3b24dbda"

_WORDLIST_CACHE: tuple[list[str], dict[str, int]] | None = None


def load_wordlist(path: Path = WORDLIST_PATH) -> tuple[list[str], dict[str, int]]:
    """Load and SHA-256-verify the cached 2,048-word BIP39 English wordlist."""
    global _WORDLIST_CACHE
    if _WORDLIST_CACHE is not None and path == WORDLIST_PATH:
        return _WORDLIST_CACHE

    raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != WORDLIST_SHA256:
        raise ValueError(
            f"BIP39 wordlist SHA-256 mismatch: got {digest}, expected {WORDLIST_SHA256}"
        )
    words = raw.decode("utf-8").splitlines()
    if len(words) != 2048:
        raise ValueError(f"Expected 2048 BIP39 words, got {len(words)}")
    index = {w: i for i, w in enumerate(words)}
    if path == WORDLIST_PATH:
        _WORDLIST_CACHE = (words, index)
    return words, index


def word_index(word: str) -> int:
    """Return the canonical 0-based BIP39 index for a single English word."""
    _, index = load_wordlist()
    if word not in index:
        raise ValueError(f"Word {word!r} is not in the BIP39 English wordlist")
    return index[word]


def verify_bip39_checksum(words: list[str]) -> tuple[str, str, bool]:
    """Validate BIP39 entropy/checksum bits for 12/15/18/21/24-word phrases.

    Returns (actual_checksum_bits, expected_checksum_bits, is_valid).
    """
    if len(words) not in (12, 15, 18, 21, 24):
        raise ValueError(f"Unsupported BIP39 word count: {len(words)}")
    _, index = load_wordlist()
    bits = "".join(f"{index[w]:011b}" for w in words)
    cs_len = len(words) // 3
    ent_len = len(bits) - cs_len
    entropy_bytes = int(bits[:ent_len], 2).to_bytes(ent_len // 8, "big")
    actual_cs = bits[ent_len:]
    expected_cs = f"{hashlib.sha256(entropy_bytes).digest()[0]:08b}"[:cs_len]
    return actual_cs, expected_cs, actual_cs == expected_cs


def sha256_commitment(salt: str, answer: str) -> str:
    """Compute ProofOfSolve SHA-256 commitment: SHA-256(UTF-8(salt + answer))."""
    return hashlib.sha256((salt + answer).encode("utf-8")).hexdigest()


def verify_commitment(answer: str, salt: str, expected_fingerprint: str) -> tuple[str, bool]:
    """Verify a reconstructed answer + salt against a published SHA-256 fingerprint."""
    digest = sha256_commitment(salt, answer)
    return digest, digest == expected_fingerprint.lower()


def filter_missing_words(
    template: list[str | None],
    *,
    salt: str | None = None,
    expected_fingerprint: str | None = None,
) -> Iterator[list[str]]:
    """Yield valid BIP39 phrases for a template with 1 or 2 missing (`None`) words.

    For 12-word phrases, each missing slot is checked against the 4-bit BIP39
    SHA-256 checksum (reducing 2,048 -> 128 candidates for 1 missing word, and
    4,194,304 -> 262,144 for 2 missing words). If `salt` and `expected_fingerprint`
    are both supplied for an archived commitment, only exact hash matches are yielded.
    """
    if len(template) not in (12, 15, 18, 21, 24):
        raise ValueError(f"Unsupported BIP39 word count: {len(template)}")
    missing = [i for i, w in enumerate(template) if w is None]
    if not (1 <= len(missing) <= 2):
        raise ValueError(f"Expected 1 or 2 missing words, got {len(missing)}")

    words, index = load_wordlist()
    cs_len = len(template) // 3
    ent_bits_len = len(template) * 11 - cs_len
    ent_bytes_len = ent_bits_len // 8
    cs_shift = 8 - cs_len
    target_fp = expected_fingerprint.lower() if expected_fingerprint else None

    fixed_vals: list[int] = [
        -1 if w is None else index[w] for w in template
    ]
    last_pos = len(template) - 1

    def check_and_emit(vals: list[int]) -> list[str] | None:
        acc = 0
        for v in vals:
            acc = (acc << 11) | v
        ent_int = acc >> cs_len
        actual_cs = acc & ((1 << cs_len) - 1)
        expected_cs = hashlib.sha256(ent_int.to_bytes(ent_bytes_len, "big")).digest()[0] >> cs_shift
        if actual_cs != expected_cs:
            return None
        phrase = [words[v] for v in vals]
        if target_fp is not None and salt is not None:
            if sha256_commitment(salt, " ".join(phrase)) != target_fp:
                return None
        return phrase

    if len(missing) == 1:
        pos = missing[0]
        vals = list(fixed_vals)
        if pos == last_pos:
            # 11-bit last word splits into (11 - cs_len) entropy bits + cs_len checksum bits.
            prefix_int = 0
            for v in vals[:-1]:
                prefix_int = (prefix_int << 11) | v
            tail_ent_bits = 11 - cs_len
            for tail in range(1 << tail_ent_bits):
                ent_int = (prefix_int << tail_ent_bits) | tail
                cs = hashlib.sha256(ent_int.to_bytes(ent_bytes_len, "big")).digest()[0] >> cs_shift
                vals[pos] = (tail << cs_len) | cs
                phrase = [words[v] for v in vals]
                if target_fp is None or salt is None or sha256_commitment(salt, " ".join(phrase)) == target_fp:
                    yield phrase
        else:
            for cand in range(2048):
                vals[pos] = cand
                hit = check_and_emit(vals)
                if hit is not None:
                    yield hit
        return

    # Exactly 2 missing words
    p1, p2 = missing
    vals = list(fixed_vals)
    if p2 == last_pos:
        tail_ent_bits = 11 - cs_len
        for c1 in range(2048):
            vals[p1] = c1
            prefix_int = 0
            for v in vals[:-1]:
                prefix_int = (prefix_int << 11) | v
            for tail in range(1 << tail_ent_bits):
                ent_int = (prefix_int << tail_ent_bits) | tail
                cs = hashlib.sha256(ent_int.to_bytes(ent_bytes_len, "big")).digest()[0] >> cs_shift
                vals[p2] = (tail << cs_len) | cs
                phrase = [words[v] for v in vals]
                if target_fp is None or salt is None or sha256_commitment(salt, " ".join(phrase)) == target_fp:
                    yield phrase
    else:
        for c1 in range(2048):
            vals[p1] = c1
            for c2 in range(2048):
                vals[p2] = c2
                hit = check_and_emit(vals)
                if hit is not None:
                    yield hit


def _self_test() -> None:
    words, _ = load_wordlist()
    assert len(words) == 2048

    # Verify against archived ProofOfSolve Puzzle #2 (Alcatraz Island)
    ans = "island bird sleep zero bar prison only club peace city phone toilet".split()
    salt = "a9d4-6sq5-k6mr-2tfg-rbur-jk6z"
    fp = "5b9434ac8b5decbff40bd3e09d29d21446f866bf580d4415cef0de9703b54fe0"

    act, exp, ok = verify_bip39_checksum(ans)
    assert ok and act == "1110" == exp
    digest, fp_ok = verify_commitment(" ".join(ans), salt, fp)
    assert fp_ok and digest == fp

    # 1-missing-word checksum filter (middle slot: ~1/16 of 2048; last slot: exact 2^7 = 128)
    t1_mid: list[str | None] = list(ans)
    t1_mid[5] = None
    cands_mid = list(filter_missing_words(t1_mid))
    assert ans in cands_mid and all(verify_bip39_checksum(c)[2] for c in cands_mid)
    exact_mid = list(filter_missing_words(t1_mid, salt=salt, expected_fingerprint=fp))
    assert exact_mid == [ans]

    t1_last: list[str | None] = list(ans)
    t1_last[-1] = None
    cands_last = list(filter_missing_words(t1_last))
    assert len(cands_last) == 128 and ans in cands_last

    # 2-missing-word filter with last slot missing (exact commitment match)
    t2: list[str | None] = list(ans)
    t2[3] = None
    t2[11] = None
    exact_2 = list(filter_missing_words(t2, salt=salt, expected_fingerprint=fp))
    assert exact_2 == [ans]

    print(
        f"bip39_verify self-test PASS: 2048 words ({WORDLIST_SHA256[:12]}...), "
        f"1-missing mid={len(cands_mid)} cands, last={len(cands_last)} cands, "
        f"2-missing exact match verified."
    )


if __name__ == "__main__":
    _self_test()
