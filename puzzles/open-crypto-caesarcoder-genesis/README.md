# CaesarCoder: Genesis Block Wallet Puzzle (Archived Post-Mortem)

> **Attribution Note (Zero Assumptions):** In `floflo777/open-crypto-puzzles`, the custom PBKDF2-HMAC-SHA512 round counts (`181505` and `200913`) on the Bitcoin Genesis Block coinbase hex with passphrase `"Satoshi Nakamoto"` belong to **CaesarCoder: Genesis Block Wallet Puzzle** (`4-solved/caesarcoder-genesis-block-wallet-puzzle-947ksats`, swept `2026-10-17`). By contrast, **Wonderabbit: Prometheus** (`4-solved/wonderabbit-prometheus-1msats`, swept `2026-09-28`) has no published ciphertext or solution (`key_material_disclosed: false`; its physical companion programme was never published online).

## Archive Metadata (Verified)

| Field | Verified Value |
| :--- | :--- |
| **Source Repository** | `floflo777/open-crypto-puzzles` (`4-solved/caesarcoder-genesis-block-wallet-puzzle-947ksats`) |
| **Author** | CaesarCoder (`github.com/caesrcd`) |
| **Status** | Solved & swept (`2026-10-17 03:40:20 UTC`, block `971,803`, escrow balance `0`) |
| **Payout Transaction** | `1c70c4745fad5bf891b9ee2a9f8b0b5cd3f328eb847eb09c9bebb92f5f7e900b` (`935,266` sats net) |
| **Target Escrow (P2WSH 2-of-2)** | `bc1qfkhx02v89u2qyyyljeczw6hu9sr437y44t7ae5yf09thrdukfqesnjg2wj` |
| **Witness Program (SHA-256)** | `4dae67a9872f1402109f9670276afc2c0758f895aafddcd089795771b7964833` |

## Cryptographic Mechanics Reproduced

1. **Coinbase Slice (`cut -b 263-400 | tr -d '\n'`):**
   The ASCII hex encoding (`138` lowercase hex chars) of Satoshi's Genesis Block coinbase headline:
   `The Times 03/Jan/2009 Chancellor on brink of second bailout for banks`
2. **128-bit Entropy & BIP39 Mnemonic:**
   `SHA-256(coinbase_hex_ascii)[:16]` = `c020f55f60b8193bd5cac836769dbf76` ->
   `scan amateur fit scrap light over fire flip cushion reject hurt ugly` (checksum `0000`).
3. **Non-Standard PBKDF2-HMAC-SHA512 Round Counts:**
   Both cosigners share the exact same mnemonic and passphrase `"Satoshi Nakamoto"` (salt `"mnemonicSatoshi Nakamoto"`), differing **only** in the PBKDF2 iteration count:
   - **Cosigner A:** `181505` rounds (Genesis block timestamp `18:15:05 UTC`) -> master fingerprint `0852014c` -> `m/48'/0'/1231006505'/2'/0/0` pubkey `027b497b1d82986ebe11bca71108ca43446c00edb069cc839638a0b76529130906`.
   - **Cosigner B:** `200913` rounds (Genesis block date `2009-01-03`) -> master fingerprint `040e2791` -> `m/48'/0'/1231006505'/2'/0/0` pubkey `033614b02e8e3aeeed9e14ac67839f85d54b694eafd91ca07f1afeb06510832ec1`.
   - **Author Calibration Vector (`000000000019d6689c08`, passphrase `"Test Example"`):** Standard `2048` rounds yields master fingerprint `b7f4182b`; `181505` rounds reproduces the author's published puzzle-setting fingerprint `3bc42789`.
4. **2-of-2 P2WSH Verification:**
   `SHA-256(OP_2 <A> <B> OP_2 OP_CHECKMULTISIG)` = `4dae67a9872f1402109f9670276afc2c0758f895aafddcd089795771b7964833`.

## Verification

```bash
python3 puzzles/open-crypto-caesarcoder-genesis/solve.py
```
