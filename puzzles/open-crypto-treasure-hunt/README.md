# Path to Greatness: Independent Multi-Lock Architecture (Synthetic Verification)

## Scope & Safety Guardrail Notice

Direct inspection of `floflo777/open-crypto-puzzles` (`2-mid-prizes/path-to-greatness-treasure-hunt-3ltc/puzzle.json`) confirmed that **Path to Greatness: Treasure Hunt** is currently **`status: "open"`** and **`verified_state: "funded-unspent"`** (`3.02608794 LTC` at live escrow `LUtL7qnm3gzxKjHcfVLSjydqhhinTVmTmS`).

Under our strict white-hat guardrails (never target active spendable wallets or derive candidate private keys for unclaimed funds), this module does **not** load live puzzle ciphertexts or test candidates against the live Litecoin escrow. Instead, [`solve.py`](solve.py) reproduces and verifies the published cryptographic architecture on:
1. The canonical **NIST FIPS-197 Appendix C.3 AES-256** test vector (`8ea2b7ca516745bfeafc49904b496089`).
2. A **100% synthetic non-wallet fixture** demonstrating the exact 4-segment independent AES-256-CBC PKCS#7 lock property.

## Documented Cryptographic Architecture

From the puzzle's published `computer_screen.jpg` specification:
- Eight clue answers concatenate to `128` ASCII bytes, partitioned into **four independent 32-byte AES-256 keys** (two clue answers per segment).
- A 32-byte `super_key` is split into **four 8-byte segments**. Each 8-byte segment is PKCS#7-padded to 16 bytes (appending `0x08` × 8) and encrypted as a single AES-256-CBC block under its 32-byte segment key and a 16-byte IV.
- **Independent Segment Oracle:** Decrypting any single 16-byte ciphertext block yields valid 8-byte PKCS#7 padding (`pt[8:] == b"\x08" * 8`) with false-positive probability $2^{-64}$ per wrong key, completely independent of the other three segments.
- Once all four 8-byte segments are reassembled into the 32-byte `super_key`, the outer payload is decrypted under AES-256-CBC with IV `b"goodluck_havefun"`.

## Verification

```bash
python3 puzzles/open-crypto-treasure-hunt/solve.py
```

Verified outputs:
- NIST FIPS-197 AES-256 block vector: `PASS`
- All 4 independent synthetic segments recovered with `0 / 1,024` neighbor-key false positives: `PASS`
- Outer AES-256-CBC synthetic non-wallet payload decrypted and PKCS#7-unpadded cleanly: `PASS`
