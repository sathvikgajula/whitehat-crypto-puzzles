# ProofOfSolve Free Puzzle #5 · Orange Beach, Alabama

## Archive Metadata (Verified)

| Field | Verified Value |
| :--- | :--- |
| **Platform** | ProofOfSolve (`https://proofofsolve.com/puzzles`) |
| **Canonical Puzzle ID** | `puzzle-5` (Puzzle `#5`; API: `https://proofofsolve.com/api/puzzle?id=puzzle-5`) |
| **Status** | Solved & paid out (archived) |
| **Opened / Solved (UTC)** | `2026-11-14T15:00:00Z` / `2026-11-17T08:10:18.912Z` |
| **Winner** | `schum-io` |
| **Payout Transaction** | `66844d19a18392abdb9d64546619aed23db1d517547cdf0df8046a8c5257b10e` (`92,426` sats) |
| **SHA-256 Fingerprint** | `1c5fd6bd7a8818257aa9b1ce5865d4be60fee022e1bc7302a7c7648da534df42` |
| **Revealed Salt** | `9png-be4w-3r6n-fbtv-kf29-cwhd` |
| **Revealed Answer** | `cotton ship wine bread coffee lion black candy blue palm wheel hospital` |

## Programmatically Decoded Cipher Layers

1. **Clue 2 (1-Based BIP39 Wordlist Initials):**
   Decodes to `HALF OF THIS SITS TO THE RIGHT OF A POOL AT A CONDO BUILDING` -> **`ship`**.
2. **Clues 4 & 8 (Double-Locked Chained Vigenère Daily Hunt):**
   First code in each lane is encrypted with that lane's picture words; each subsequent code is Vigenère-encrypted twice (with the lane's picture words AND the previous decrypted word):
   - Lane 1 (`TORGATLEMONSPIDER`): `ESRBEGTRS`, `TSEAETXCDZ`, `XIQUEXCXZYGD` -> `LEAVENING`, `PANZANELLA`, `PUMPERNICKEL` -> **`bread`** (Clue 4).
   - Lane 2 (`ZORBITCANDLEHAMMER`): `CWJQMGUEE`, `VDNHYUGIXKK`, `BVRTLLOOKY` -> `DISPENSER`, `THERMOMETER`, `JAWBREAKER` -> **`candy`** (Clue 8).
3. **Clue 10 (5×5 Polybius Square):**
   Decodes to `I WAS NOT NATIVE TO THE AREA BEFORE THE BEST WESTERN PREMIER WAS BUILT IN TWENTY SIXTEEN TO TWENTY SEVENTEEN BUT NOW I AM` -> **`palm`**.

## Complete 12-Word Mapping

| # | Seed Word | BIP39 Index | Mechanism |
| :-: | :--- | :-: | :--- |
| 01 | `cotton` | `390` | Audio tune clue |
| 02 | `ship` | `1584` | 1-based BIP39 wordlist initials |
| 03 | `wine` | `2012` | Locked SV clue (spectrogram key `PINKSHELL`) |
| 04 | `bread` | `219` | Double-locked chained Vigenère Lane 1 |
| 05 | `coffee` | `361` | Audio tones clue |
| 06 | `lion` | `1041` | Street View clue (Safari Club) |
| 07 | `black` | `183` | Sheet-music clue |
| 08 | `candy` | `266` | Double-locked chained Vigenère Lane 2 |
| 09 | `blue` | `194` | Street View clue (May 2024 Walgreens) |
| 10 | `palm` | `1274` | 5×5 Polybius square |
| 11 | `wheel` | `2000` | Locked SV clue (`TRAILERLIFTPARTS`) |
| 12 | `hospital` | `879` | Locked SV clue (`FOURTHOUSANDANDTWOTHOUSANDTWOHUNDREDFIFTYSQFT`) |

## Verification

```bash
python3 puzzles/proofofsolve-puzzle-5/solve.py
```

- **BIP39 4-bit checksum:** `1111` (`PASS`)
- **SHA-256(`salt + answer`):** `1c5fd6bd7a8818257aa9b1ce5865d4be60fee022e1bc7302a7c7648da534df42` (`PASS`)
