# ProofOfSolve Free Puzzle #3 · Mount Vernon, Virginia

## Archive Metadata (Verified)

| Field | Verified Value |
| :--- | :--- |
| **Platform** | ProofOfSolve (`https://proofofsolve.com/puzzles`) |
| **Canonical Puzzle ID** | `mount-vernon` (Puzzle `#3`; API: `https://proofofsolve.com/api/puzzle?id=mount-vernon`) |
| **Status** | Solved & paid out (archived) |
| **Opened / Solved (UTC)** | `2026-10-31T15:00:00Z` / `2026-10-31T17:00:02.284Z` |
| **Winner** | `Nightsolver` |
| **Payout Transaction** | `728920e3007ab127496be3c568a04d7c7243fe4c754a54462bcd819e2301e317` (`151,346` sats) |
| **SHA-256 Fingerprint** | `d59268255545de753d9a4c00fb1bcdc7015e0b46fd337f5ba21a051ad89440a7` |
| **Revealed Salt** | `tq47-g89b-mtsm-mrzu-xrv7-uhsj` |
| **Revealed Answer** | `wall oval brick river vault pink dog corn august other arrow wheat` |

## Cryptographic & Clue Breakdown

- **Clues 1, 2, 12 (Keyed Street View Locks):** Unlocked via Street View key phrases `Stained glass`, `Papa John's`, and `Mount Vernon Capital Campaign`.
- **Clue 9 (Chained Vigenère Daily Hunt):** Four ciphertexts `QAJRKJV RUCI CMEMQWG AIF`, where code 1 uses key `MOUNTVERNON` and each subsequent code uses the previous plaintext as its Vigenère key:
  1. `VigenèreDec("QAJRKJV", "MOUNTVERNON")` -> `EMPEROR`
  2. `VigenèreDec("RUCI", "EMPEROR")` -> `NINE`
  3. `VigenèreDec("CMEMQWG", "NINE")` -> `PERIDOT`
  4. `VigenèreDec("AIF", "PERIDOT")` -> `LEO`
  Together with the Street View date (`Aug 2017`) -> **`august`**.

| # | Seed Word | BIP39 Index | Basis |
| :-: | :--- | :-: | :--- |
| 01 | `wall` | `1973` | Locked SV clue (`Stained glass`): rebuilt wall behind the house |
| 02 | `oval` | `1261` | Locked SV clue (`Papa John's`): shape of bowling green grass in front of main house |
| 03 | `brick` | `221` | Brick enclosure surrounding George Washington's tomb |
| 04 | `river` | `1494` | Potomac River bordering Mount Vernon |
| 05 | `vault` | `1934` | Original burial vault (Old Vault) |
| 06 | `pink` | `1320` | Color of trees near George Washington's first tomb |
| 07 | `dog` | `516` | Dog sitting on the wharf looking at the camera |
| 08 | `corn` | `387` | Crop grown at the bottom of the property |
| 09 | `august` | `121` | Chained Vigenère (`EMPEROR`, `NINE`, `PERIDOT`, `LEO`) |
| 10 | `other` | `1256` | First word on woods trail sign heading back up to the house |
| 11 | `arrow` | `101` | Pre-Washington arrowheads found on the property |
| 12 | `wheat` | `1999` | Locked SV clue (`Mount Vernon Capital Campaign`): crop processed by horses in barn |

## Verification

```bash
python3 puzzles/proofofsolve-puzzle-3/solve.py
```

- **BIP39 4-bit checksum:** `1111` (`PASS`)
- **SHA-256(`salt + answer`):** `d59268255545de753d9a4c00fb1bcdc7015e0b46fd337f5ba21a051ad89440a7` (`PASS`)
