# GSMG.IO 5 BTC Puzzle — Deterministic Initial Layers

## Scope & Safety Guardrail

- **Source:** Public community-verified layers archived in `puzzlehunt/gsmgio-5btc-puzzle`.
- **Guardrail:** [`verify_layers.py`](verify_layers.py) verifies **only** the deterministic, publicly documented initial cipher and steganographic checkpoints (Layers 0 through 6). It performs **zero** private-key derivation or candidate testing against the live prize address (`1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`).

## Verified Deterministic Checkpoint Chain

| Layer | Mechanism | Verified Output / Digest |
| :--- | :--- | :--- |
| **Layer 0** | Counterclockwise spiral of 14×14 binary matrix (`puzzle.png`) | `gsmg.io/theseedisplanted` (+ 4 trailing `0` bits) |
| **Layer 1** | `SHA-256("causality")` (Phase 2 OpenSSL password) | `eb3efb5151e6255994711fe8f2264427ceeebf88109e1d7fad5b0a8b6d07e5bf` |
| **Layer 2** | `SHA-256` of 7-part Phase 3 key (incl. Bitcoin v0.1 `main.cpp:1616` reversed coinbase hex + chess FEN after `Rg6-c6`) | `1a57c572caf3cf722e41f5f9cf99ffacff06728a43032dd44c481c77d2ec30d5` |
| **Layer 3** | Pure-Python OpenSSL `EVP_BytesToKey(SHA-256)` + AES-256-CBC decryption of Phase 3.2 `Salted__` blob | `2,422`-byte plaintext starting `"I've been waiting for you..."` |
| **Layer 4** | `latin1 -> cp273` (IBM EBCDIC 1141) + Beaufort(`THEMATRIXHASYOU`) on Phase 3.2.1 | `"YOURLIFEISTHESUMOFAREMAINDEROFANUNBALANCEDEQUATION..."` |
| **Layer 5** | VIC Straddling Checkerboard (`FUBCDORA.LETHINGKYMVPS.JQZXW`, rows `1`/`4`) on Phase 3.2.2 | `"INCASEYOUMANAGETOCRACKTHISTHEPRIVATEKEYSBELONGTOHALFANDBETTERHALFANDTHEYALSONEEDFUNDSTOLIVE"` |
| **Layer 6** | SalPhaseIon gate: `SHA-256(GSMGIO5BTCPUZZLECHALLENGE...)`, `a/b` binary, and `a..i,o` decimal->hex->ASCII | `89727c59...6a32`, `matrixsumlist`, `enter`, `lastwordsbeforearchichoice`, `thispassword` |

## Verification

```bash
python3 puzzles/gsmg-onion/verify_layers.py
```
