#!/usr/bin/env python3
"""Deterministic verification of the public initial cipher/stego layers of the GSMG.IO 5 BTC Puzzle.

STRICT WHITE-HAT GUARDRAIL:
  Verifies ONLY the publicly solved, community-documented deterministic layers
  (Phase 0 binary spiral, Phase 1/2/3/SalPhaseIon SHA-256 keys, Phase 3.2 OpenSSL
  AES-256-CBC decryption, EBCDIC cp273/1141 + Beaufort cipher, VIC straddling
  checkerboard, and SalPhaseIon binary/base-conversion layers).
  Performs ZERO private-key derivation or testing against the live prize address.

Source: https://github.com/puzzlehunt/gsmgio-5btc-puzzle
"""

from __future__ import annotations

import base64
import hashlib
import importlib.util
import sys
from pathlib import Path

_AES_SPEC = importlib.util.spec_from_file_location(
    "p2g_aes",
    Path(__file__).resolve().parents[1] / "open-crypto-treasure-hunt" / "solve.py",
)
assert _AES_SPEC is not None and _AES_SPEC.loader is not None
_AES_MOD = importlib.util.module_from_spec(_AES_SPEC)
_AES_SPEC.loader.exec_module(_AES_MOD)
aes256_cbc_decrypt_raw = _AES_MOD.aes256_cbc_decrypt_raw

# Phase 0: 14x14 binary matrix from https://gsmg.io/puzzle (black/blue=1, yellow/white=0)
PHASE0_MATRIX = [
    [0, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0],
    [1, 1, 1, 1, 0, 0, 1, 1, 1, 0, 1, 0, 1, 1],
    [1, 1, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1],
    [0, 1, 1, 0, 1, 0, 0, 0, 0, 1, 1, 1, 0, 1],
    [0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0],
    [1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 0, 1, 1],
    [1, 0, 0, 1, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0],
    [1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
    [0, 0, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1],
    [1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 0, 1],
    [1, 1, 0, 1, 0, 0, 0, 0, 0, 1, 1, 0, 1, 1],
    [1, 1, 1, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0],
    [0, 1, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 1, 0],
    [0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 1],
]

# Phase 3.2: Public OpenSSL AES-256-CBC Base64 payload (Salted__, SHA-256 EVP_BytesToKey)
PHASE32_BLOB_B64 = (
    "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"
)


def decode_ccw_spiral(grid: list[list[int]]) -> tuple[str, list[int]]:
    top, bottom, left, right = 0, len(grid) - 1, 0, len(grid[0]) - 1
    bits: list[int] = []
    while top <= bottom and left <= right:
        for r in range(top, bottom + 1):
            bits.append(grid[r][left])
        left += 1
        for c in range(left, right + 1):
            bits.append(grid[bottom][c])
        bottom -= 1
        if left <= right:
            for r in range(bottom, top - 1, -1):
                bits.append(grid[r][right])
            right -= 1
        if top <= bottom:
            for c in range(right, left - 1, -1):
                bits.append(grid[top][c])
            top += 1
    n_bytes = len(bits) // 8
    text = "".join(chr(int("".join(map(str, bits[i * 8 : (i + 1) * 8])), 2)) for i in range(n_bytes))
    return text, bits[n_bytes * 8 :]


def openssl_evp_bytes_to_key_sha256(password: bytes, salt: bytes) -> tuple[bytes, bytes]:
    """OpenSSL EVP_BytesToKey with SHA-256 (1 iteration) -> 32-byte key + 16-byte IV."""
    d1 = hashlib.sha256(password + salt).digest()
    d2 = hashlib.sha256(d1 + password + salt).digest()
    return d1, d2[:16]


def decrypt_openssl_aes256_cbc_sha256(blob_b64: str, password: str) -> bytes:
    raw = base64.b64decode(blob_b64)
    assert raw[:8] == b"Salted__"
    salt = raw[8:16]
    ct = raw[16:]
    key, iv = openssl_evp_bytes_to_key_sha256(password.encode("utf-8"), salt)
    padded = aes256_cbc_decrypt_raw(ct, key, iv)
    pad_len = padded[-1]
    assert 1 <= pad_len <= 16 and padded[-pad_len:] == bytes([pad_len]) * pad_len
    return padded[:-pad_len]


def beaufort_decrypt(ct: str, key: str) -> str:
    k = key.upper()
    return "".join(chr((ord(k[i % len(k)]) - ord(c.upper())) % 26 + 65) for i, c in enumerate(ct))


def decode_vic_checkerboard(digits: str, alphabet: str = "FUBCDORA.LETHINGKYMVPS.JQZXW") -> str:
    top_cols = [0, 2, 3, 5, 6, 7, 8, 9]
    table = {str(col): ch for col, ch in zip(top_cols, alphabet[:8])}
    table.update({f"1{col}": ch for col, ch in enumerate(alphabet[8:18])})
    table.update({f"4{col}": ch for col, ch in enumerate(alphabet[18:28])})
    out: list[str] = []
    i = 0
    while i < len(digits):
        if digits[i] in ("1", "4"):
            out.append(table[digits[i : i + 2]])
            i += 2
        else:
            out.append(table[digits[i]])
            i += 1
    return "".join(out)


def decode_ab_binary(text: str) -> str:
    bits = text.replace(" ", "").replace("a", "0").replace("b", "1")
    return "".join(chr(int(bits[i : i + 8], 2)) for i in range(0, len(bits), 8))


def decode_salphaseion_decimal(text: str) -> str:
    digit_map = dict(zip("abcdefghio", "1234567890"))
    val = int("".join(digit_map[ch] for ch in text.split()))
    hex_str = f"{val:x}"
    if len(hex_str) % 2:
        hex_str = "0" + hex_str
    return bytes.fromhex(hex_str).decode("ascii")


def main() -> int:
    print("GSMG.IO 5 BTC Puzzle — Deterministic Initial Cipher/Stego Layer Verification")
    print("-" * 78)

    # Layer 0: 14x14 binary matrix spiral
    url0, rem4 = decode_ccw_spiral(PHASE0_MATRIX)
    assert url0 == "gsmg.io/theseedisplanted" and rem4 == [0, 0, 0, 0]
    print(f"Layer 0 (14x14 spiral)  : {url0} (trailing 4 bits={rem4}) -> PASS")

    # Layer 1 & 2: Phase 2 and Phase 3 SHA-256 keys
    key_p2 = hashlib.sha256(b"causality").hexdigest()
    assert key_p2 == "eb3efb5151e6255994711fe8f2264427ceeebf88109e1d7fad5b0a8b6d07e5bf"
    print(f"Layer 1 (Phase 2 key)   : SHA256('causality') = {key_p2[:16]}... -> PASS")

    phase3_parts = (
        "causality"
        "Safenet"
        "Luna"
        "HSM"
        "11110"
        "0x736B6E616220726F662074756F6C69616220646E6F63657320666F206B6E697262206E6F20726F6C6C65636E61684320393030322F6E614A2F33302073656D695420656854"
        "B5KR/1r5B/2R5/2b1p1p1/2P1k1P1/1p2P2p/1P2P2P/3N1N2 b - - 0 1"
    )
    key_p3 = hashlib.sha256(phase3_parts.encode("ascii")).hexdigest()
    assert key_p3 == "1a57c572caf3cf722e41f5f9cf99ffacff06728a43032dd44c481c77d2ec30d5"
    print(f"Layer 2 (Phase 3 key)   : SHA256(7 parts)     = {key_p3[:16]}... -> PASS")

    # Layer 3: Phase 3.2 OpenSSL AES-256-CBC decryption (pure Python EVP_BytesToKey SHA-256)
    key_p32 = hashlib.sha256(
        b"jacquefrescogiveitjustonesecondheisenbergsuncertaintyprinciple"
    ).hexdigest()
    assert key_p32 == "250f37726d6862939f723edc4f993fde9d33c6004aab4f2203d9ee489d61ce4c"
    p32_bytes = decrypt_openssl_aes256_cbc_sha256(PHASE32_BLOB_B64, key_p32)
    p32_lines = p32_bytes.splitlines()
    assert p32_lines[0].startswith(b"I've been waiting for you.")
    print(f"Layer 3 (Phase 3.2 AES) : decrypted {len(p32_bytes)} bytes ('{p32_lines[0][:35].decode()}...') -> PASS")

    # Layer 4: Phase 3.2.1 EBCDIC 1141 (cp273) + Beaufort('THEMATRIXHASYOU')
    beau_ct = p32_lines[4].decode("latin1").encode("cp273").decode("ascii")
    assert beau_ct.startswith("vtkvplmepphluwahtzmj")
    beau_pt = beaufort_decrypt(beau_ct, "THEMATRIXHASYOU")
    assert beau_pt.startswith("YOURLIFEISTHESUMOFAREMAINDEROFANUNBALANCEDEQUATION")
    print(f"Layer 4 (EBCDIC+Beaufort): '{beau_pt[:50]}...' -> PASS")

    # Layer 5: Phase 3.2.2 VIC straddling checkerboard
    vic_ct = p32_lines[6].decode("ascii")
    vic_pt = decode_vic_checkerboard(vic_ct)
    assert vic_pt == "INCASEYOUMANAGETOCRACKTHISTHEPRIVATEKEYSBELONGTOHALFANDBETTERHALFANDTHEYALSONEEDFUNDSTOLIVE"
    print(f"Layer 5 (VIC cipher)    : '{vic_pt[:55]}...' -> PASS")

    # Layer 6: SalPhaseIon URL hash + binary & decimal-to-hex gates
    sal_hash = hashlib.sha256(
        b"GSMGIO5BTCPUZZLECHALLENGE1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe"
    ).hexdigest()
    assert sal_hash == "89727c598b9cd1cf8873f27cb7057f050645ddb6a7a157a110239ac0152f6a32"
    w_bin1 = decode_ab_binary(
        "a b b a b b a b a b b a a a a b a b b b a b a a a b b b a a b a a b b a b a a b "
        "a b b b b a a a a b b b a a b b a b b b a b a b a b b a b b a b a b b a b b a a "
        "a b b a b a a b a b b b a a b b a b b b a b a a"
    )
    w_bin2 = decode_ab_binary("a b b a a b a b a b b a b b b a a b b b a b a a a b b a a b a b a b b b a a b a")
    w_dec1 = decode_salphaseion_decimal(
        "a g d a f a o a h e i e c g g c h g i c b b h c g b e h c f c o "
        "a b i c f d h h c d b b c a g b d a i o b b g b e a d e d d e"
    )
    w_dec2 = decode_salphaseion_decimal("c f o b f d h g d o b d g o o i i g d o c d a o o f i d h")
    assert (w_bin1, w_bin2) == ("matrixsumlist", "enter")
    assert (w_dec1, w_dec2) == ("lastwordsbeforearchichoice", "thispassword")
    print(f"Layer 6 (SalPhaseIon)   : {sal_hash[:16]}... | {w_bin1}, {w_bin2}, {w_dec1}, {w_dec2} -> PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
