# ProofOfSolve Free Puzzle #6 · Boston, Massachusetts

## Archive Metadata (Verified)

| Field | Verified Value |
| :--- | :--- |
| **Platform** | ProofOfSolve (`https://proofofsolve.com/puzzles`) |
| **Canonical Puzzle ID** | `puzzle-6` (Puzzle `#6`; API: `https://proofofsolve.com/api/puzzle?id=puzzle-6`) |
| **Status** | Solved & paid out (archived) |
| **Opened / Solved (UTC)** | `2026-11-21T15:00:00Z` / `2026-12-02T11:13:54.272Z` |
| **Winner** | `wog00` |
| **Payout Transaction** | `9535d8e71402f229d7ec458afe3610ccaa6f5509caf6a0d2657147123e7817ec` (`215,596` sats) |
| **SHA-256 Fingerprint** | `6696ec098a09b0541bcb091fafd5f903b7ea6cb70e77e60f706b5293740e2f26` |
| **Revealed Salt** | `xjzk-jfgv-bp7g-y2dq-v2zm-udyd` |
| **Revealed Answer** | `meat window three island wing elevator green black blue muffin dog garden` |

## Programmatically Decoded Cipher Layers

1. **Clues 1 & 5 (Double-Locked Chained Vigenère Daily Hunt):**
   - Lane 1 (`BETFINROCKETMUFFIN`): `PROSCIUTTO`, `MORTADELLA`, `FRANKFURTER` -> **`meat`** (Clue 1).
   - Lane 2 (`SADPILROCKETMUFFIN`): `AIRFOILS`, `AILERONS`, `PRIMARIES` -> **`wing`** (Clue 5).
2. **Clue 2 (Periodic Table Melting-Point Chain):**
   Takes the first 2 digits of each element's melting point (°C) as the atomic number of the next chemical symbol (`Y` 1526->`15 P`, `Zr` 1855->`18 Ar`, `Hf` 2233->`22 Ti`, `Tb` 1356->`13 Al`, `Pd` 1555->`15 P`, `Tb`->`Al`, `Lu` 1652->`16 S`, `Zr`->`Ar`, `B` 2076->`20 Ca`, `Au` 1064->`10 Ne`, `Ho` 1461->`14 Si`, `Lu`->`S`, `Hf`->`Ti`, `Sm` 1072->`10 Ne`) -> **`PARTIALPALSARCANESISTINE`** -> **`window`**.
3. **Clue 7 (Unicode Grade-1 Braille -> Atbash -> Word Unscramble):**
   Braille decodes to `WLDM HVZHLMH ...`, Atbash maps it to `DOWN SEASONS SHADES THE THAT THE GO COLOR WITH CHANGING UP ENTRANCE THESE OF FAMOUS OF ON THE THIS MUSEUMS ALMOST AND WHATS` -> **`green`**.
4. **Clue 8 (1-Based BIP39 Wordlist Initials):**
   Decodes to `IN APRIL TWENTY TWELVE ON VAN NESS STREET IN FRONT OF FENWAY THERE WAS A BUS ON THE ROAD WHAT IS THE COLOR OF THE CAR BEHIND IT` -> **`black`**.
5. **Clue 10 (5×5 Polybius -> Atbash -> Word Unscramble):**
   Polybius decodes to `SRH UILN GBKV ...`, Atbash maps it to `HIS FROM TYPE THEIR LITTLE THIS OF WHERE ACROSS ITS RIDE WINDOW FOOD STORE ON STARTED THIS PAUL SERVES` -> **`muffin`**.
6. **Clue 11 (Element-Symbol Carrier Words, A=1 `H` .. Z=26 `Fe`):**
   Each of the 20 carrier words (`allies`, `blasphemy`, ..., `playback`) embeds the chemical symbol whose atomic number matches its letter -> **`COPPERRACCOONSNEEZES`** -> **`dog`**.
7. **Clue 12 (Element-Symbol Carrier Words, A=1 `H` .. Z=26 `Fe`):**
   Each of the 31 carrier words (`derive`, `eruption`, ..., `personal`) embeds the corresponding element symbol -> **`WHATSURROUNDSRICHARDPARKERSROCK`** -> **`garden`**.

## Complete 12-Word Mapping

| # | Seed Word | BIP39 Index | Mechanism |
| :-: | :--- | :-: | :--- |
| 01 | `meat` | `1104` | Double-locked chained Vigenère Lane 1 |
| 02 | `window` | `2011` | Element melting-point chain (`PARTIALPALSARCANESISTINE`) |
| 03 | `three` | `1800` | Sheet-music clue |
| 04 | `island` | `947` | Audio tones clue |
| 05 | `wing` | `2013` | Double-locked chained Vigenère Lane 2 |
| 06 | `elevator` | `575` | Audio tune clue |
| 07 | `green` | `818` | Grade-1 Braille + Atbash + word scramble |
| 08 | `black` | `183` | 1-based BIP39 wordlist initials |
| 09 | `blue` | `194` | Spectrogram key (`WALTBLUEDOGGYSANDWHICH`) |
| 10 | `muffin` | `1161` | Polybius + Atbash + word scramble |
| 11 | `dog` | `516` | Element-symbol carrier words (`COPPERRACCOONSNEEZES`) |
| 12 | `garden` | `765` | Element-symbol carrier words (`WHATSURROUNDSRICHARDPARKERSROCK`) |

## Verification

```bash
python3 puzzles/proofofsolve-puzzle-6/solve.py
```

- **BIP39 4-bit checksum:** `1101` (`PASS`)
- **SHA-256(`salt + answer`):** `6696ec098a09b0541bcb091fafd5f903b7ea6cb70e77e60f706b5293740e2f26` (`PASS`)
