# ProofOfSolve Free Puzzle #1 · Meridian, Mississippi

## Archive Metadata (Verified)

| Field | Verified Value |
| :--- | :--- |
| **Platform** | ProofOfSolve (`https://proofofsolve.com/puzzles`) |
| **Canonical Puzzle ID** | `meridian` (Puzzle `#1`; API: `https://proofofsolve.com/api/puzzle?id=meridian`) |
| **Status** | Solved & paid out (archived) |
| **Opened / Solved (UTC)** | `2026-10-24T11:00:00Z` / `2026-10-25T11:31:51.802Z` |
| **Winner** | `trittic` |
| **Payout Transaction** | `b41c387d8b8f3e331e96fd1dcbed24af426e6ea6dba12138d52483304c41407a` (`151,458` sats) |
| **SHA-256 Fingerprint** | `f5398c3db138e13a56cbff7bd697aa6031f249d345e48bb95059bb534e7559ef` |
| **Revealed Salt** | `cqjn-4r9u-zbf2-msmx-tt36-7qgp` |
| **Revealed Answer** | `rich hill palm slide waste antique head horse flag pool eagle track` |

## Clue Summary

Clues 1–11 are historical Google Street View spots across Meridian, Mississippi (including `2457 Highland Ave`, `4011 35th Ave`, `Toomsuba KOA`, `Highland Park`, `Bonita Lakes Park`, and `Old Highway 80`), and Clue 12 is a railroad riddle (`track`).

| # | Seed Word | BIP39 Index | Summary |
| :-: | :--- | :-: | :--- |
| 01 | `rich` | `1482` | Former resident name on Highland Ave (May 2013 historical Street View) |
| 02 | `hill` | `861` | Street name of former Meridian bowling alley |
| 03 | `palm` | `1274` | Former VCR rental / mini-golf renamed with pink sign before Burger King (Mar 2014) |
| 04 | `slide` | `1628` | Water slide ride in Toomsuba |
| 05 | `waste` | `1981` | Green container word in driveway at 4011 35th Ave |
| 06 | `antique` | `79` | 1909 Dentzel carousel animals in Highland Park |
| 07 | `head` | `848` | Downtown barber/hair shop sign across from post office (through Jul 2016) |
| 08 | `horse` | `878` | Statue surrounded by rocks overlooking Bonita Reservoir |
| 09 | `flag` | `705` | Lone flagpole overlooking cemetery on Old Highway 80 |
| 10 | `pool` | `1344` | Partially buried pool on odd-shaped Highland Ave lot |
| 11 | `eagle` | `552` | Abandoned athletic field emblem in Highland Park |
| 12 | `track` | `1844` | Riddle: Meridian railroads started in the 1860s |

## Verification

```bash
python3 puzzles/proofofsolve-puzzle-1/solve.py
```

- **BIP39 4-bit checksum:** `0100` (`PASS`)
- **SHA-256(`salt + answer`):** `f5398c3db138e13a56cbff7bd697aa6031f249d345e48bb95059bb534e7559ef` (`PASS`)
