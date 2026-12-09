# White-Hat Crypto Puzzles

Reproducible solver scripts and verification write-ups for archived cryptographic puzzles, CTF challenges, and non-spendable commitments.

## Shared Utilities

- [`utils/bip39_verify.py`](utils/bip39_verify.py) — SHA-256-verified local BIP39 English wordlist cache (`utils/bip39-en.txt`, digest `2f5eed53a4727b4bf8880d8f3f199efc90e58503646d9ff8eff3a2ed3b24dbda`), 4-bit/N-bit BIP39 checksum validator, `SHA-256(salt + answer)` commitment verifier, and 1–2 missing-word BIP39 checksum filter.

## Solved Index

| Puzzle ID | Platform | Category | Status | SHA-256 Verification |
| :--- | :--- | :--- | :--- | :--- |
| [proofofsolve-puzzle-1](puzzles/proofofsolve-puzzle-1/README.md) (`meridian`) | ProofOfSolve | Archived Street View OSINT / BIP39 Commitment | Verified (Solved 2026-10-25) | `f5398c3db138e13a56cbff7bd697aa6031f249d345e48bb95059bb534e7559ef` (`PASS`) |
| [proofofsolve-puzzle-2](puzzles/proofofsolve-puzzle-2/README.md) (`alcatraz`) | ProofOfSolve | Archived Street View OSINT / BIP39 Commitment | Verified (Solved 2026-10-24) | `5b9434ac8b5decbff40bd3e09d29d21446f866bf580d4415cef0de9703b54fe0` (`PASS`) |
| [proofofsolve-puzzle-3](puzzles/proofofsolve-puzzle-3/README.md) (`mount-vernon`) | ProofOfSolve | Chained Vigenère / Street View / BIP39 Commitment | Verified (Solved 2026-10-31) | `d59268255545de753d9a4c00fb1bcdc7015e0b46fd337f5ba21a051ad89440a7` (`PASS`) |
| [proofofsolve-puzzle-4](puzzles/proofofsolve-puzzle-4/README.md) (`puzzle-4`) | ProofOfSolve | Polybius / Chained Vigenère / BIP39 Initials / Book Cipher / A1Z26 / ASCII | Verified (Solved 2026-11-07) | `0acb960d15fe0b59e46e4e31c6f8aa749435b9f608b479dc313481ba1fa7a924` (`PASS`) |
| [proofofsolve-puzzle-5](puzzles/proofofsolve-puzzle-5/README.md) (`puzzle-5`) | ProofOfSolve | Double-Locked Vigenère / BIP39 Initials / Polybius / BIP39 Commitment | Verified (Solved 2026-11-17) | `1c5fd6bd7a8818257aa9b1ce5865d4be60fee022e1bc7302a7c7648da534df42` (`PASS`) |
| [proofofsolve-puzzle-6](puzzles/proofofsolve-puzzle-6/README.md) (`puzzle-6`) | ProofOfSolve | Double-Locked Vigenère / Melting-Point & Element Ciphers / Braille+Atbash / Polybius+Atbash | Verified (Solved 2026-12-02) | `6696ec098a09b0541bcb091fafd5f903b7ea6cb70e77e60f706b5293740e2f26` (`PASS`) |
| [open-crypto-caesarcoder-genesis](puzzles/open-crypto-caesarcoder-genesis/README.md) | `open-crypto-puzzles` | Custom PBKDF2-HMAC-SHA512 (`181505`/`200913`) / BIP48 2-of-2 P2WSH Post-Mortem | Verified (Solved 2026-10-17) | P2WSH `4dae67a9872f1402109f9670276afc2c0758f895aafddcd089795771b7964833` (`PASS`) |
| [open-crypto-treasure-hunt](puzzles/open-crypto-treasure-hunt/README.md) | `open-crypto-puzzles` | 4-Segment Independent AES-256-CBC PKCS#7 Lock Architecture | Synthetic Non-Wallet Fixture (Live 3.026 LTC Escrow Excluded) | NIST FIPS-197 + 4/4 Synthetic Locks (`PASS`) |
| [phy-challenge-ecc](puzzles/phy-challenge-ecc/README.md) | BitcoinTalk (`topic=5584952`) | Pure Algebraic `secp256k1` Inspection (71-bit / 9-byte `s`, Affine Nonce Invariant) | Algebraic Analysis Only (No Live Key Search) | ECDSA `u1*G + u2*Q == R` + Factor Proof (`PASS`) |
| [gsmg-onion](puzzles/gsmg-onion/README.md) | GSMG.IO 5 BTC Puzzle | Deterministic Initial Layers (14×14 Spiral / SHA-256 / OpenSSL AES-256-CBC / EBCDIC+Beaufort / VIC / SalPhaseIon) | Public Checkpoints Verified (No Live Key Search) | Layers 0–6 Deterministic Chain (`PASS`) |
| [evm-ctf](puzzles/evm-ctf/README.md) | OpenZeppelin Ethernaut | Smart-Contract War Game (`ethernaut-01-fallback` `receive()` Ownership Escalation) | Offline Local Reproduction | Python State-Machine Proof + Foundry Test (`PASS`) |
