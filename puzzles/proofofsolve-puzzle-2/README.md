# ProofOfSolve Free Puzzle #2 · Alcatraz Island

## Archive Metadata (Verified)

| Field | Verified Value |
| :--- | :--- |
| **Platform** | ProofOfSolve (`https://proofofsolve.com/puzzles`) |
| **Canonical Puzzle ID** | `alcatraz` (Puzzle `#2`; URL: `https://proofofsolve.com/puzzle?id=alcatraz`, API: `https://proofofsolve.com/api/puzzle?id=alcatraz`) |
| **Title** | Alcatraz Island |
| **Status** | Solved & paid out (archived; non-targetable) |
| **Opened (UTC)** | `2026-10-24T11:00:00Z` |
| **Solved (UTC)** | `2026-10-24T11:31:38Z` (31 minutes) |
| **Winner** | `Anonymous` |
| **Payout Transaction** | `8cb8dd217cf10b3641cf5df37816b3ed837425020c2a5ea4fb9aa9d150df271c` (`151,527` sats) |
| **Pre-Launch SHA-256 Fingerprint** | `5b9434ac8b5decbff40bd3e09d29d21446f866bf580d4415cef0de9703b54fe0` |
| **Revealed Salt** | `a9d4-6sq5-k6mr-2tfg-rbur-jk6z` |
| **Revealed Answer (12 BIP39 words)** | `island bird sleep zero bar prison only club peace city phone toilet` |

> **Archive ID Note:** On `proofofsolve.com`, Free Puzzle #2 is indexed under `"id": "alcatraz"` in `https://proofofsolve.com/puzzles.json` rather than `puzzle-2`. All clues, reveal spots, salt, and pre-launch SHA-256 commitment were fetched directly from the public archive endpoints without authentication.

## Commitment Scheme

Verified from `https://proofofsolve.com/puzzles.js` (line 239):

```text
fingerprint = SHA-256(UTF-8(salt + answer))
```

where `salt` and `answer` (space-separated lowercase BIP39 English words) are concatenated directly with no delimiter:

```text
a9d4-6sq5-k6mr-2tfg-rbur-jk6zisland bird sleep zero bar prison only club peace city phone toilet
```

## Step-by-Step Clue Breakdown

Each clue resolves to one word from the canonical 2,048-word BIP39 English wordlist (`https://proofofsolve.com/bip39-en.js`). Textual extraction rules and visual observations were verified directly against the official reveal photos (`https://proofofsolve.com/img/reveal/alcatraz/clue-01.jpg` through `clue-12.jpg`).

| # | Official Clue Text | Basis / Verified Source | Word | BIP39 Index (0-based) |
| :-: | :--- | :--- | :--- | :-: |
| 01 | *The 5th word on the first sign you see at Alcatraz.* | Dock sign (`clue-01.jpg`): `UNITED STATES PENITENTIARY / ALCATRAZ ISLAND \| AREA 12 ACRES ...` -> 5th word | `island` | `947` |
| 02 | *The only thing that has always been free to go back and forth as it pleases since the prison was built. You can find a lot of them right below the lighthouse.* | Street View below Alcatraz Lighthouse (`clue-02.jpg`): seagulls flying overhead | `bird` | `180` |
| 03 | *What Frank Morris and his buddies were supposed to be doing that night. This one is just a riddle: there's no Street View spot to find.* | Riddle: during the June 1962 escape, Frank Morris and the Anglin brothers left dummy heads in their beds to appear asleep | `sleep` | `1625` |
| 04 | *The middle number of the cell numbers where 5 hostages were shot during a prison revolt. Spell it out as a word.* | Battle of Alcatraz plaque (`clue-04.jpg`): *"shot five hostages in cells 402 and 403."* Common middle digit is `0` -> spelled out | `zero` | `2045` |
| 05 | *There are so many of these here that there are too many to count. They're made of steel. This one is just a riddle: there's no Street View spot to find.* | Riddle + cellhouse photo (`clue-05.jpg`): rows of steel prison bars | `bar` | `147` |
| 06 | *The sign outside room 397: third line down, all the way to the right, last word.* | Battle of Alcatraz plaque across from cell 397 (`clue-06.jpg`, `clue-06-2.jpg`), right-most column line 3: `In response, Marines shelled the prison` -> last word | `prison` | `1368` |
| 07 | *The stairs on Broadway have a sign on them. What is the last word?* | Hanging sign across the stairway next to `BROADWAY` (`clue-07.jpg`): `Authorized Personnel Only` -> last word | `only` | `1240` |
| 08 | *In D Block there is a sign. The last word of its first sentence.* | D Block `ISOLATION` plaque by cell 8 (`clue-08-2.jpg`), opening quote: `"He'd go to the Hole. That was my club."` -> last word | `club` | `353` |
| 09 | *When you go into the recreation yard and look up, what's the first word you see?* | Alcatraz water tower graffiti (`clue-09.jpg`): `PEACE AND FREEDOM / WELCOME / HOME OF THE FREE INDIAN LAND` -> first word | `peace` | `1294` |
| 10 | *Look south from the island. What do you see? Not one building, not a bridge: the whole thing.* | Street View looking south across San Francisco Bay (`clue-10.jpg`): the San Francisco skyline | `city` | `331` |
| 11 | *Inside the guard shack, right next to where prisoners could talk on the phone, a flashlight hangs on the wall. What is hanging below it?* | Street View inside the control booth (`clue-11.jpg`): wall-mounted telephone directly below the flashlight | `phone` | `1308` |
| 12 | *Every cell had one. Prisoners sat on it, but it wasn't the bed.* | Street View cell interior (`clue-12.jpg`): cell toilet | `toilet` | `1822` |

## Reproducible Verification

Run the standalone Python 3 solver (standard library only):

```bash
python3 puzzles/proofofsolve-puzzle-2/solve.py
```

Verified outputs:
- **Reconstructed 12-word phrase:** `island bird sleep zero bar prison only club peace city phone toilet`
- **BIP39 4-bit SHA-256 checksum:** `1110` (expected `1110` -> `PASS`)
- **Computed SHA-256 commitment:** `5b9434ac8b5decbff40bd3e09d29d21446f866bf580d4415cef0de9703b54fe0` (`PASS`)
