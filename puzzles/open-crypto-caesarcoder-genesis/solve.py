#!/usr/bin/env python3
"""Post-mortem verifier for CaesarCoder: Genesis Block Wallet Puzzle (947,620 sats, SOLVED).

Archived & emptied escrow (swept 2026-10-17, block 971,803, txid
1c70c4745fad5bf891b9ee2a9f8b0b5cd3f328eb847eb09c9bebb92f5f7e900b).
Source: https://github.com/floflo777/open-crypto-puzzles/tree/main/4-solved/caesarcoder-genesis-block-wallet-puzzle-947ksats

Reproduces (standard library only, zero external dependencies):
  1. Genesis block coinbase text hex (cut -b 263-400 of raw genesis hex) -> SHA-256[:16] -> 12-word BIP39 mnemonic.
  2. Author's published non-wallet test vector ('000000000019d6689c08', passphrase 'Test Example')
     at both standard 2,048 rounds (b7f4182b) and custom 181,505 rounds (3bc42789).
  3. Both cosigners' custom PBKDF2-HMAC-SHA512 round counts (181505 = 18:15:05 UTC, 200913 = 2009-01-03)
     with passphrase 'Satoshi Nakamoto', BIP32 master fingerprints, BIP48 m/48'/0'/1231006505'/2'/0/0
     public keys, and the 2-of-2 P2WSH witness program SHA-256.
"""

from __future__ import annotations

import hashlib
import hmac
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from utils.bip39_verify import load_wordlist, verify_bip39_checksum

# secp256k1 domain parameters
P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
G = (
    0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
    0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8,
)

COINBASE_TEXT = b"The Times 03/Jan/2009 Chancellor on brink of second bailout for banks"
EXPECTED_ENTROPY_HEX = "c020f55f60b8193bd5cac836769dbf76"
EXPECTED_MNEMONIC = "scan amateur fit scrap light over fire flip cushion reject hurt ugly"
PASSPHRASE = "Satoshi Nakamoto"
EXPECTED_WITNESS_PROGRAM = "4dae67a9872f1402109f9670276afc2c0758f895aafddcd089795771b7964833"


def point_add(p1: tuple[int, int] | None, p2: tuple[int, int] | None) -> tuple[int, int] | None:
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2 and y1 != y2:
        return None
    if x1 == x2:
        lam = (3 * x1 * x1 * pow(2 * y1, P - 2, P)) % P
    else:
        lam = ((y2 - y1) * pow((x2 - x1) % P, P - 2, P)) % P
    x3 = (lam * lam - x1 - x2) % P
    y3 = (lam * (x1 - x3) - y1) % P
    return (x3, y3)


def scalar_mul(k: int, pt: tuple[int, int] = G) -> tuple[int, int]:
    res: tuple[int, int] | None = None
    addend: tuple[int, int] | None = pt
    while k:
        if k & 1:
            res = point_add(res, addend)
        addend = point_add(addend, addend)
        k >>= 1
    assert res is not None
    return res


def compressed_pubkey(priv_int: int) -> bytes:
    x, y = scalar_mul(priv_int)
    return (b"\x02" if y % 2 == 0 else b"\x03") + x.to_bytes(32, "big")


def hash160(data: bytes) -> bytes:
    return hashlib.new("ripemd160", hashlib.sha256(data).digest()).digest()


def bip32_master(seed: bytes) -> tuple[int, bytes]:
    digest = hmac.new(b"Bitcoin seed", seed, hashlib.sha512).digest()
    return int.from_bytes(digest[:32], "big"), digest[32:]


def bip32_ckd_priv(key_int: int, chain_code: bytes, index: int) -> tuple[int, bytes]:
    if index >= 0x80000000:
        data = b"\x00" + key_int.to_bytes(32, "big") + struct.pack(">I", index)
    else:
        data = compressed_pubkey(key_int) + struct.pack(">I", index)
    digest = hmac.new(chain_code, data, hashlib.sha512).digest()
    child_key = (int.from_bytes(digest[:32], "big") + key_int) % N
    return child_key, digest[32:]


def entropy128_to_mnemonic(entropy: bytes) -> str:
    assert len(entropy) == 16
    wordlist, _ = load_wordlist()
    bits = "".join(f"{b:08b}" for b in entropy)
    cs = f"{hashlib.sha256(entropy).digest()[0]:08b}"[:4]
    all_bits = bits + cs
    return " ".join(wordlist[int(all_bits[i : i + 11], 2)] for i in range(0, 132, 11))


def derive_master_fingerprint(mnemonic: str, passphrase: str, rounds: int) -> tuple[bytes, int, bytes]:
    seed = hashlib.pbkdf2_hmac(
        "sha512",
        mnemonic.encode("utf-8"),
        ("mnemonic" + passphrase).encode("utf-8"),
        rounds,
        64,
    )
    mk, cc = bip32_master(seed)
    fp = hash160(compressed_pubkey(mk))[:4]
    return fp, mk, cc


def main() -> int:
    print("CaesarCoder: Genesis Block Wallet Puzzle (Archived Post-Mortem)")
    print("-" * 72)

    # Step 1: Coinbase text hex (cut -b 263-400) -> SHA-256[:16] -> BIP39 mnemonic
    coinbase_hex = COINBASE_TEXT.hex()
    assert len(coinbase_hex) == 138
    entropy = hashlib.sha256(coinbase_hex.encode("ascii")).digest()[:16]
    assert entropy.hex() == EXPECTED_ENTROPY_HEX
    mnemonic = entropy128_to_mnemonic(entropy)
    assert mnemonic == EXPECTED_MNEMONIC
    act_cs, exp_cs, cs_ok = verify_bip39_checksum(mnemonic.split())
    assert cs_ok
    print(f"Coinbase hex (138B) : {coinbase_hex[:32]}...{coinbase_hex[-16:]}")
    print(f"128-bit entropy     : {entropy.hex()}")
    print(f"BIP39 mnemonic      : {mnemonic} (checksum {act_cs}=={exp_cs} PASS)")

    # Step 2: Author's published non-wallet test vector ('000000000019d6689c08', 'Test Example')
    tv_ent = hashlib.sha256(b"000000000019d6689c08").digest()[:16]
    tv_mn = entropy128_to_mnemonic(tv_ent)
    assert tv_mn.split()[0] == "host"
    for rounds, expected_fp in [(2048, "b7f4182b"), (181505, "3bc42789")]:
        fp, _, _ = derive_master_fingerprint(tv_mn, "Test Example", rounds)
        assert fp.hex() == expected_fp
        print(f"Author vector ({rounds:6d} rounds): first_word=host fp={fp.hex()} -> PASS")

    # Step 3: Both cosigners at m/48'/0'/1231006505'/2'/0/0
    # Account 1231006505 = Genesis block Unix timestamp (2009-01-03 18:15:05 UTC)
    path = [48 | 0x80000000, 0 | 0x80000000, 1231006505 | 0x80000000, 2 | 0x80000000, 0, 0]
    cosigner_specs = [
        ("A", 181505, "0852014c", "027b497b1d82986ebe11bca71108ca43446c00edb069cc839638a0b76529130906"),
        ("B", 200913, "040e2791", "033614b02e8e3aeeed9e14ac67839f85d54b694eafd91ca07f1afeb06510832ec1"),
    ]
    pubkeys: list[bytes] = []
    for label, rounds, exp_fp, exp_pub in cosigner_specs:
        fp, k, cc = derive_master_fingerprint(mnemonic, PASSPHRASE, rounds)
        assert fp.hex() == exp_fp
        for idx in path:
            k, cc = bip32_ckd_priv(k, cc, idx)
        pub = compressed_pubkey(k)
        assert pub.hex() == exp_pub
        pubkeys.append(pub)
        print(f"Cosigner {label} ({rounds} rounds): fp={fp.hex()} pub={pub.hex()} -> PASS")

    # Step 4: 2-of-2 P2WSH witness script OP_2 <A> <B> OP_2 OP_CHECKMULTISIG
    witness_script = b"\x52\x21" + pubkeys[0] + b"\x21" + pubkeys[1] + b"\x52\xae"
    witness_program = hashlib.sha256(witness_script).hexdigest()
    assert witness_program == EXPECTED_WITNESS_PROGRAM
    print(f"2-of-2 P2WSH program: {witness_program} -> PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
