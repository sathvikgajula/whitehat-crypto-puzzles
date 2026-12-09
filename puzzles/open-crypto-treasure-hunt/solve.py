#!/usr/bin/env python3
"""Synthetic non-wallet verification of the Path to Greatness 4-segment AES-256-CBC lock scheme.

SAFETY GUARDRAIL NOTICE:
  In `floflo777/open-crypto-puzzles` (`2-mid-prizes/path-to-greatness-treasure-hunt-3ltc`),
  Path to Greatness: Treasure Hunt is verified `status: "open"` / `funded-unspent` (3.026 LTC).
  Per strict white-hat guardrails, this script NEVER touches live puzzle ciphertexts, never
  targets the live Litecoin escrow, and runs strictly on:
    1. Official NIST FIPS-197 Appendix C.3 AES-256 test vector.
    2. A 100% synthetic non-wallet fixture reproducing the documented 4-segment independent
       AES-256-CBC PKCS#7 padding oracle architecture (each 8-byte segment padded with
       8 bytes of 0x08 -> 2^-64 false-positive rate per independent segment).
"""

from __future__ import annotations

import hashlib
import sys

# --- Minimal pure-Python FIPS-197 AES-256 (standard library only) ---

SBOX = (
    0x63,0x7C,0x77,0x7B,0xF2,0x6B,0x6F,0xC5,0x30,0x01,0x67,0x2B,0xFE,0xD7,0xAB,0x76,
    0xCA,0x82,0xC9,0x7D,0xFA,0x59,0x47,0xF0,0xAD,0xD4,0xA2,0xAF,0x9C,0xA4,0x72,0xC0,
    0xB7,0xFD,0x93,0x26,0x36,0x3F,0xF7,0xCC,0x34,0xA5,0xE5,0xF1,0x71,0xD8,0x31,0x15,
    0x04,0xC7,0x23,0xC3,0x18,0x96,0x05,0x9A,0x07,0x12,0x80,0xE2,0xEB,0x27,0xB2,0x75,
    0x09,0x83,0x2C,0x1A,0x1B,0x6E,0x5A,0xA0,0x52,0x3B,0xD6,0xB3,0x29,0xE3,0x2F,0x84,
    0x53,0xD1,0x00,0xED,0x20,0xFC,0xB1,0x5B,0x6A,0xCB,0xBE,0x39,0x4A,0x4C,0x58,0xCF,
    0xD0,0xEF,0xAA,0xFB,0x43,0x4D,0x33,0x85,0x45,0xF9,0x02,0x7F,0x50,0x3C,0x9F,0xA8,
    0x51,0xA3,0x40,0x8F,0x92,0x9D,0x38,0xF5,0xBC,0xB6,0xDA,0x21,0x10,0xFF,0xF3,0xD2,
    0xCD,0x0C,0x13,0xEC,0x5F,0x97,0x44,0x17,0xC4,0xA7,0x7E,0x3D,0x64,0x5D,0x19,0x73,
    0x60,0x81,0x4F,0xDC,0x22,0x2A,0x90,0x88,0x46,0xEE,0xB8,0x14,0xDE,0x5E,0x0B,0xDB,
    0xE0,0x32,0x3A,0x0A,0x49,0x06,0x24,0x5C,0xC2,0xD3,0xAC,0x62,0x91,0x95,0xE4,0x79,
    0xE7,0xC8,0x37,0x6D,0x8D,0xD5,0x4E,0xA9,0x6C,0x56,0xF4,0xEA,0x65,0x7A,0xAE,0x08,
    0xBA,0x78,0x25,0x2E,0x1C,0xA6,0xB4,0xC6,0xE8,0xDD,0x74,0x1F,0x4B,0xBD,0x8B,0x8A,
    0x70,0x3E,0xB5,0x66,0x48,0x03,0xF6,0x0E,0x61,0x35,0x57,0xB9,0x86,0xC1,0x1D,0x9E,
    0xE1,0xF8,0x98,0x11,0x69,0xD9,0x8E,0x94,0x9B,0x1E,0x87,0xE9,0xCE,0x55,0x28,0xDF,
    0x8C,0xA1,0x89,0x0D,0xBF,0xE6,0x42,0x68,0x41,0x99,0x2D,0x0F,0xB0,0x54,0xBB,0x16,
)
INV_SBOX = tuple(SBOX.index(i) for i in range(256))
RCON = (0x00, 0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80)


def _xtime(a: int) -> int:
    return ((a << 1) ^ 0x1B) & 0xFF if (a & 0x80) else (a << 1)


def _gmul(a: int, b: int) -> int:
    p = 0
    for _ in range(8):
        if b & 1:
            p ^= a
        a = _xtime(a)
        b >>= 1
    return p


def _expand_key_256(key: bytes) -> list[list[int]]:
    assert len(key) == 32
    w = [list(key[i : i + 4]) for i in range(0, 32, 4)]
    for i in range(8, 60):
        t = list(w[i - 1])
        if i % 8 == 0:
            t = [SBOX[t[1]] ^ RCON[i // 8], SBOX[t[2]], SBOX[t[3]], SBOX[t[0]]]
        elif i % 8 == 4:
            t = [SBOX[b] for b in t]
        w.append([w[i - 8][j] ^ t[j] for j in range(4)])
    return [[b for col in w[r * 4 : (r + 1) * 4] for b in col] for r in range(15)]


def _add_rk(s: list[int], rk: list[int]) -> list[int]:
    return [a ^ b for a, b in zip(s, rk)]


def _shift_rows(s: list[int]) -> list[int]:
    return [
        s[0], s[5], s[10], s[15],
        s[4], s[9], s[14], s[3],
        s[8], s[13], s[2], s[7],
        s[12], s[1], s[6], s[11],
    ]


def _inv_shift_rows(s: list[int]) -> list[int]:
    return [
        s[0], s[13], s[10], s[7],
        s[4], s[1], s[14], s[11],
        s[8], s[5], s[2], s[15],
        s[12], s[9], s[6], s[3],
    ]


def _mix_cols(s: list[int]) -> list[int]:
    out = [0] * 16
    for c in range(4):
        i = c * 4
        a0, a1, a2, a3 = s[i], s[i + 1], s[i + 2], s[i + 3]
        out[i] = _gmul(a0, 2) ^ _gmul(a1, 3) ^ a2 ^ a3
        out[i + 1] = a0 ^ _gmul(a1, 2) ^ _gmul(a2, 3) ^ a3
        out[i + 2] = a0 ^ a1 ^ _gmul(a2, 2) ^ _gmul(a3, 3)
        out[i + 3] = _gmul(a0, 3) ^ a1 ^ a2 ^ _gmul(a3, 2)
    return out


def _inv_mix_cols(s: list[int]) -> list[int]:
    out = [0] * 16
    for c in range(4):
        i = c * 4
        a0, a1, a2, a3 = s[i], s[i + 1], s[i + 2], s[i + 3]
        out[i] = _gmul(a0, 14) ^ _gmul(a1, 11) ^ _gmul(a2, 13) ^ _gmul(a3, 9)
        out[i + 1] = _gmul(a0, 9) ^ _gmul(a1, 14) ^ _gmul(a2, 11) ^ _gmul(a3, 13)
        out[i + 2] = _gmul(a0, 13) ^ _gmul(a1, 9) ^ _gmul(a2, 14) ^ _gmul(a3, 11)
        out[i + 3] = _gmul(a0, 11) ^ _gmul(a1, 13) ^ _gmul(a2, 9) ^ _gmul(a3, 14)
    return out


def aes256_encrypt_block(block: bytes, key: bytes) -> bytes:
    rks = _expand_key_256(key)
    s = _add_rk(list(block), rks[0])
    for r in range(1, 14):
        s = _mix_cols(_shift_rows([SBOX[b] for b in s]))
        s = _add_rk(s, rks[r])
    s = _add_rk(_shift_rows([SBOX[b] for b in s]), rks[14])
    return bytes(s)


def aes256_decrypt_block(block: bytes, key: bytes) -> bytes:
    rks = _expand_key_256(key)
    s = _add_rk(list(block), rks[14])
    for r in range(13, 0, -1):
        s = [INV_SBOX[b] for b in _inv_shift_rows(s)]
        s = _inv_mix_cols(_add_rk(s, rks[r]))
    s = _add_rk([INV_SBOX[b] for b in _inv_shift_rows(s)], rks[0])
    return bytes(s)


def aes256_cbc_encrypt(plaintext: bytes, key: bytes, iv: bytes) -> bytes:
    assert len(iv) == 16
    pad_len = 16 - (len(plaintext) % 16)
    padded = plaintext + bytes([pad_len]) * pad_len
    out = bytearray()
    prev = iv
    for i in range(0, len(padded), 16):
        xored = bytes(a ^ b for a, b in zip(padded[i : i + 16], prev))
        ct = aes256_encrypt_block(xored, key)
        out.extend(ct)
        prev = ct
    return bytes(out)


def aes256_cbc_decrypt_raw(ciphertext: bytes, key: bytes, iv: bytes) -> bytes:
    assert len(iv) == 16 and len(ciphertext) % 16 == 0
    out = bytearray()
    prev = iv
    for i in range(0, len(ciphertext), 16):
        blk = ciphertext[i : i + 16]
        pt = bytes(a ^ b for a, b in zip(aes256_decrypt_block(blk, key), prev))
        out.extend(pt)
        prev = blk
    return bytes(out)


def verify_segment_lock(ct_block: bytes, candidate_key: bytes, iv: bytes) -> bytes | None:
    """Independent per-segment oracle: valid iff trailing 8 bytes == 0x08 * 8 (FPR = 2^-64)."""
    assert len(ct_block) == 16 and len(candidate_key) == 32 and len(iv) == 16
    pt = aes256_cbc_decrypt_raw(ct_block, candidate_key, iv)
    if pt[8:] == b"\x08" * 8:
        return pt[:8]
    return None


def main() -> int:
    print("Path to Greatness: Independent 4-Segment AES-256-CBC Lock Verification (Synthetic)")
    print("-" * 78)

    # 1. NIST FIPS-197 Appendix C.3 AES-256 canonical test vector
    nist_key = bytes.fromhex("000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f")
    nist_pt = bytes.fromhex("00112233445566778899aabbccddeeff")
    nist_ct = bytes.fromhex("8ea2b7ca516745bfeafc49904b496089")
    assert aes256_encrypt_block(nist_pt, nist_key) == nist_ct
    assert aes256_decrypt_block(nist_ct, nist_key) == nist_pt
    print(f"NIST FIPS-197 AES-256 vector : {nist_ct.hex()} -> PASS")

    # 2. Synthetic 4-segment super_key fixture (NON-WALLET, strictly synthetic)
    synthetic_super_key = hashlib.sha256(b"synthetic-p2g-non-wallet-super-key").digest()
    synthetic_clues = [
        (b"SYNTHETIC_CLUE01", b"SYNTHETIC_CLUE02", b"SYNTHETIC_IV_001"),
        (b"SYNTHETIC_CLUE03", b"SYNTHETIC_CLUE04", b"SYNTHETIC_IV_002"),
        (b"SYNTHETIC_CLUE05", b"SYNTHETIC_CLUE06", b"SYNTHETIC_IV_003"),
        (b"SYNTHETIC_CLUE07", b"SYNTHETIC_CLUE08", b"SYNTHETIC_IV_004"),
    ]
    segment_cts: list[bytes] = []
    for idx, (c_a, c_b, iv) in enumerate(synthetic_clues):
        seg_key = c_a + c_b
        assert len(seg_key) == 32 and len(iv) == 16
        seg_plain = synthetic_super_key[idx * 8 : (idx + 1) * 8]
        ct = aes256_cbc_encrypt(seg_plain, seg_key, iv)
        assert len(ct) == 16
        segment_cts.append(ct)

    # 3. Verify independent per-segment unlock + 1,024 mutated neighbor rejections per segment
    recovered = bytearray()
    for idx, ((c_a, c_b, iv), ct) in enumerate(zip(synthetic_clues, segment_cts), 1):
        seg_key = c_a + c_b
        seg = verify_segment_lock(ct, seg_key, iv)
        assert seg == synthetic_super_key[(idx - 1) * 8 : idx * 8]
        recovered.extend(seg)

        false_positives = 0
        for tweak in range(1, 257):
            mut = bytearray(seg_key)
            mut[tweak % 32] ^= (tweak & 0xFF) or 1
            if verify_segment_lock(ct, bytes(mut), iv) is not None:
                false_positives += 1
        assert false_positives == 0
        print(
            f"Segment {idx} independent lock  : pt={seg.hex()} "
            f"(256 neighbor keys rejected, 0 FP) -> PASS"
        )

    assert bytes(recovered) == synthetic_super_key

    # 4. Outer layer decryption using assembled 32-byte super_key + documented IV format
    outer_iv = b"goodluck_havefun"
    synthetic_payload = b"SYNTHETIC_NON_WALLET_PAYLOAD_VERIFIED_OK_1234567"
    outer_ct = aes256_cbc_encrypt(synthetic_payload, synthetic_super_key, outer_iv)
    raw_dec = aes256_cbc_decrypt_raw(outer_ct, bytes(recovered), outer_iv)
    pad_len = raw_dec[-1]
    assert raw_dec[-pad_len:] == bytes([pad_len]) * pad_len
    assert raw_dec[:-pad_len] == synthetic_payload
    print(f"Outer AES-256-CBC payload    : {raw_dec[:-pad_len].decode('ascii')} -> PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
