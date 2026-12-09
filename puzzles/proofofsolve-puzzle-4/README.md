# ProofOfSolve Free Puzzle #4 · Lafayette, Louisiana

## Archive Metadata (Verified)

| Field | Verified Value |
| :--- | :--- |
| **Platform** | ProofOfSolve (`https://proofofsolve.com/puzzles`) |
| **Canonical Puzzle ID** | `puzzle-4` (Puzzle `#4`; API: `https://proofofsolve.com/api/puzzle?id=puzzle-4`) |
| **Status** | Solved & paid out (archived) |
| **Opened / Solved (UTC)** | `2026-11-07T15:00:00Z` / `2026-11-07T15:47:32.016Z` |
| **Winner** | `oncedegen` |
| **Payout Transaction** | `835fd988a61bf6ef75871e4cfcfe6982369796869a97a96747bc812d01392044` (`92,290` sats) |
| **SHA-256 Fingerprint** | `0acb960d15fe0b59e46e4e31c6f8aa749435b9f608b479dc313481ba1fa7a924` |
| **Revealed Salt** | `cqgx-jc5y-48kq-uaue-ufa6-dvc4` |
| **Revealed Answer** | `hockey arch hospital bike horse love chicken ranch shop pink property coin` |

## Programmatically Decoded Cipher Layers

1. **Clue 3 (5×5 Polybius Square, I/J merged):**
   Decodes to `AN EMPTY LOT NOW SITS ON LANDRY STREET WHAT USED TO BE THERE` -> **`hospital`**.
2. **Clues 6 & 10 (Bidirectional Chained Vigenère Daily Hunt):**
   Hunt sign key: `YOURINNERSTRENGTH` (forward for Lane 1, reversed `HTGNERTSRENNIRUOY` for Lane 2; each subsequent code uses the prior plaintext as its key):
   - Lane 1 (`MQNFJRE HKVYMIU YTCWTRJH`) -> `OCTOBER`, `TICKLED`, `FLAMINGO` -> **`pink`** (Clue 10).
   - Lane 2 (`UBR PPPEQDU CTSLZ`) -> `NIL`, `CHERISH`, `AMOUR` -> **`love`** (Clue 6).
3. **Clue 8 (1-Based BIP39 Wordlist Initials):**
   Maps each 1-based BIP39 index to the first letter of its BIP39 English word -> `A RICH COMMUNITY WITHIN THE COMMUNITY` -> **`ranch`**.
4. **Clue 9 (Bitcoin Whitepaper Book Cipher):**
   Uses ProofOfSolve's edition (`https://proofofsolve.com/whitepaper.pdf`) with 1-based `Page.Line.Word` (whole word) and `Page.Line.Word.Letter` (single character) on the visible typeset lines -> `WHAT USED TO BE IN FRONT OF REDS` (Shop Rite at 220 Doucet Rd) -> **`shop`**.
5. **Clue 11 (A1Z26):**
   Decodes to `A SIGN IN FRONT OF AN APARTMENT BUILDING ON RIM ROAD SECOND WORD` -> **`property`**.
6. **Clue 12 (ASCII Decimal):**
   Decodes to `YELLOW AND RED SIGN FIRST WORD BEHIND THE OLD MR GATTIS ON THE THRUWAY` -> **`coin`**.

## Complete 12-Word Mapping

| # | Seed Word | BIP39 Index | Mechanism |
| :-: | :--- | :-: | :--- |
| 01 | `hockey` | `867` | Locked SV clue (`Classic Golden Pecans`) |
| 02 | `arch` | `88` | Street View clue |
| 03 | `hospital` | `879` | 5×5 Polybius square |
| 04 | `bike` | `177` | Street View ghost-bike memorial |
| 05 | `horse` | `878` | Locked SV clue (`Still Pop In During Lent`) |
| 06 | `love` | `1059` | Chained Vigenère Lane 2 (`NIL`, `CHERISH`, `AMOUR`) |
| 07 | `chicken` | `317` | Locked SV clue (`Super Sale`) |
| 08 | `ranch` | `1420` | 1-based BIP39 wordlist initials |
| 09 | `shop` | `1589` | Bitcoin whitepaper PDF book cipher |
| 10 | `pink` | `1320` | Chained Vigenère Lane 1 (`OCTOBER`, `TICKLED`, `FLAMINGO`) |
| 11 | `property` | `1379` | A1Z26 |
| 12 | `coin` | `363` | ASCII decimal |

## Verification

```bash
python3 puzzles/proofofsolve-puzzle-4/solve.py
```

- **BIP39 4-bit checksum:** `1011` (`PASS`)
- **SHA-256(`salt + answer`):** `0acb960d15fe0b59e46e4e31c6f8aa749435b9f608b479dc313481ba1fa7a924` (`PASS`)
