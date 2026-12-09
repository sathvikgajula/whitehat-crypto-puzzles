#!/usr/bin/env python3
"""Pure algebraic secp256k1 analysis of Phy Challenge (BitcoinTalk topic=5584952).

STRICT WHITE-HAT GUARDRAIL:
  This script performs purely mathematical/algebraic inspection of the published
  compact ECDSA signature (header, r, s) and signed OP message z. It performs ZERO
  private-key brute-forcing, ZERO Kangaroo/BSGS discrete-log searches, and NEVER
  attempts to recover or sweep live funds. Linear nonce-key relation identities
  are self-tested strictly on a synthetic toy private key.
"""

from __future__ import annotations

import base64
import hashlib
import math
import sys

# secp256k1 domain parameters (SEC 2)
P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
A = 0
B = 7
G = (
    0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
    0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8,
)

# Published OP signed message (BitcoinTalk topic=5584952, Post #1, 959 bytes, no trailing LF)
SIGNED_MESSAGE = (
    "A purely P2P version of modular values would allow online\n"
    "payments to be sent directly from one party to another without going through the "
    "fractional reserve banking system. Digital signatures provide part of the solution, "
    "but the main benefits are lost if a trusted third party is still required to prevent "
    "private key recovery. We propose a solution to the problem using a peer-to-peer network. "
    "The network spacestamps information by carefully measuring it into an ongoing chain of "
    "phylo-based proof-of-equivalence, forming a record that cannot be changed without redoing "
    "the proof-of-equivalence. The chain not only serves as proof of the sequence of events "
    "witnessed, but proof that it serves the chain. The network itself requires minimal structure.\n\n"
    "=================\n\n"
    "The kTimesG 2026/06/05 Bitcoin has worst weekly fall since 2022\n\n"
    "looks bad this bearish cycle around and no end is in sight, so here's a puzzle for "
    "everyone, no loose ends, no hashing."
)

# Published corrected Base64 compact signature (Post #1, 2026-07-30 edit restoring leading 'J')
SIGNATURE_B64 = (
    "J0d1vHyLWQXkQWZBhfQmZWu8jgXA54DgLx+bPJQNBrL4"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAABbiQspK6Gr2bE="
)


def on_curve(pt: tuple[int, int]) -> bool:
    x, y = pt
    return (y * y - (pow(x, 3, P) + A * x + B)) % P == 0


def point_neg(pt: tuple[int, int] | None) -> tuple[int, int] | None:
    return None if pt is None else (pt[0], (-pt[1]) % P)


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


def scalar_mul(k: int, pt: tuple[int, int] = G) -> tuple[int, int] | None:
    k %= N
    res: tuple[int, int] | None = None
    addend: tuple[int, int] | None = pt
    while k:
        if k & 1:
            res = point_add(res, addend)
        addend = point_add(addend, addend)
        k >>= 1
    return res


def bip137_message_hash(msg: bytes) -> int:
    if len(msg) < 0xFD:
        varint = bytes([len(msg)])
    elif len(msg) <= 0xFFFF:
        varint = b"\xfd" + len(msg).to_bytes(2, "little")
    else:
        raise ValueError("Message too long")
    prefixed = b"\x18Bitcoin Signed Message:\n" + varint + msg
    return int.from_bytes(hashlib.sha256(hashlib.sha256(prefixed).digest()).digest(), "big")


def is_prime_deterministic_64(n: int) -> bool:
    """Deterministic Miller-Rabin primality test valid for all n < 2^64."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == p:
            return True
        if n % p == 0:
            return False
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def factor_int(n: int) -> list[int]:
    factors: list[int] = []
    rem = n
    d = 2
    while d * d <= rem and d < 200_000:
        while rem % d == 0:
            factors.append(d)
            rem //= d
        d += 1 if d == 2 else 2
    if rem > 1:
        factors.append(rem)
    return factors


def verify_synthetic_linear_nonce_identity() -> None:
    """Algebraically verify k = a*d + b (mod n) recovery strictly on a synthetic toy key."""
    d_syn = 0x1337C0DECAFEBABE
    a_syn = 7
    b_syn = 42
    k_syn = (a_syn * d_syn + b_syn) % N
    z_syn = int.from_bytes(hashlib.sha256(b"synthetic-linear-nonce-vector").digest(), "big") % N

    R_syn = scalar_mul(k_syn, G)
    assert R_syn is not None
    r_syn = R_syn[0] % N
    s_syn = (pow(k_syn, N - 2, N) * (z_syn + r_syn * d_syn)) % N

    # From s*k == z + r*d (mod n) and k == a*d + b (mod n):
    #   s*(a*d + b) == z + r*d  =>  d*(r - s*a) == s*b - z (mod n)
    u1_syn = (z_syn * pow(s_syn, N - 2, N)) % N
    u2_syn = (r_syn * pow(s_syn, N - 2, N)) % N
    d_recovered = ((b_syn - u1_syn) * pow((u2_syn - a_syn) % N, N - 2, N)) % N
    assert d_recovered == d_syn


def main() -> int:
    print("Phy Challenge (BitcoinTalk topic=5584952) — Pure Algebraic secp256k1 Inspection")
    print("-" * 78)

    # 1. Verify generator G on secp256k1
    assert on_curve(G), "Generator G must satisfy y^2 == x^3 + 7 (mod p)"
    assert scalar_mul(N, G) is None, "n * G must equal point at infinity"

    # 2. Decode 65-byte BIP-137 compact signature
    sig = base64.b64decode(SIGNATURE_B64)
    assert len(sig) == 65
    header = sig[0]
    recid = (header - 27) & 3
    r = int.from_bytes(sig[1:33], "big")
    s = int.from_bytes(sig[33:65], "big")
    assert header == 0x27 and recid == 0  # BIP-137 P2WPKH compressed, even R_y
    assert 1 <= r < N and 1 <= s < N

    # 3. Compute BIP-137 double-SHA-256 digest z
    msg_bytes = SIGNED_MESSAGE.encode("utf-8")
    assert len(msg_bytes) == 959
    z = bip137_message_hash(msg_bytes)

    # 4. Lift r to R on secp256k1 (secp256k1 has p == 3 (mod 4))
    y2 = (pow(r, 3, P) + 7) % P
    y = pow(y2, (P + 1) // 4, P)
    assert pow(y, 2, P) == y2
    if (y & 1) != (recid & 1):
        y = P - y
    R = (r, y)
    assert on_curve(R)

    # 5. Recover public key Q = r^-1 * (s*R - z*G) and verify ECDSA equation
    r_inv = pow(r, N - 2, N)
    s_inv = pow(s, N - 2, N)
    Q = scalar_mul(r_inv, point_add(scalar_mul(s, R), point_neg(scalar_mul(z, G))))
    assert Q is not None and on_curve(Q)

    u1 = (z * s_inv) % N
    u2 = (r * s_inv) % N
    R_verify = point_add(scalar_mul(u1, G), scalar_mul(u2, Q))
    assert R_verify == R and R_verify[0] % N == r

    q_comp = (b"\x02" if Q[1] % 2 == 0 else b"\x03") + Q[0].to_bytes(32, "big")
    assert q_comp.hex() == "02425afdd1716149faf414b6fdb96d5e7afc8ce42496042f4df559c80a7c6650eb"

    # 6. Inspect short-s structure (9 significant bytes / 71 bits / 185 leading zero bits)
    s_bits = s.bit_length()
    s_bytes = (s_bits + 7) // 8
    leading_zero_bits = 256 - s_bits
    factors = factor_int(s)
    assert math.prod(factors) == s
    assert all(is_prime_deterministic_64(f) for f in factors)

    # 7. Algebraic invariant verification (strictly synthetic toy key, zero live search)
    verify_synthetic_linear_nonce_identity()

    print(f"Signed message len : {len(msg_bytes)} bytes")
    print(f"BIP-137 header     : 0x{header:02x} (P2WPKH compressed, recid={recid})")
    print(f"z (double-SHA256)  : 0x{z:064x}")
    print(f"r ({r.bit_length():3d} bits)       : 0x{r:064x}")
    print(f"s ({s_bits:3d} bits, {s_bytes} B)  : 0x{s:064x}")
    print(f"Leading 0-bits (s) : {leading_zero_bits} bits (random probability ~ 2^-{leading_zero_bits})")
    print(f"Prime factors of s : {' * '.join(map(str, factors))} (all proven prime)")
    print(f"Recovered Q (comp) : {q_comp.hex()}")
    print(f"Curve & ECDSA check: on_curve(G, R, Q)=True, u1*G + u2*Q == R -> PASS")
    print(f"Affine line k=u1+u2*d (mod n):")
    print(f"  u1 = z*s^-1 mod n: 0x{u1:064x}")
    print(f"  u2 = r*s^-1 mod n: 0x{u2:064x}")
    print(f"  Single-signature lattice det = n ({N.bit_length()} bits); synthetic k=a*d+b check -> PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
