# Phy Challenge — Pure Algebraic `secp256k1` Inspection

## Scope & Safety Guardrail

- **Source:** BitcoinTalk `topic=5584952` (*Phy Challenge*, posted `2026-06-05` by `kTimesG`, corrected `2026-07-30` to restore the leading Base64 character `'J'`).
- **Status:** Open / funded (`800,000` sats reported in thread).
- **Guardrail:** [`analyze.py`](analyze.py) performs **purely algebraic and structural inspection** of the published signature tuple `(header, r, s, z)` and recovered public key `Q`. It performs zero private-key brute-forcing, zero Kangaroo/BSGS searches, and never targets or sweeps live funds.

## Verified Thread Parameters

| Parameter | Verified Value |
| :--- | :--- |
| **Signed Message Length** | `959` bytes (exact OP text, no trailing newline) |
| **BIP-137 Header Byte** | `0x27` (`39` -> P2WPKH compressed, `recid = 0`, even $R_y$) |
| **Message Hash $z$** | `0xbc4fda25213e0528c531760d82529fd2ac59570ee028f9909f1c83915e481d3f` |
| **Signature $r$ (`255` bits)** | `0x4775bc7c8b5905e441664185f426656bbc8e05c0e780e02f1f9b3c940d06b2f8` |
| **Signature $s$ (`71` bits / `9` bytes)** | `0x00000000000000000000000000000000000000000000005b890b292ba1abd9b1` |
| **Recovered Public Key $Q$ (compressed)** | `02425afdd1716149faf414b6fdb96d5e7afc8ce42496042f4df559c80a7c6650eb` |

## Algebraic Findings

1. **Curve & Signature Validity:**
   - $G$, $R = (r, y_R)$, and $Q = r^{-1}(s R - z G)$ all satisfy the `secp256k1` curve equation $y^2 \equiv x^3 + 7 \pmod p$.
   - The ECDSA verification identity $u_1 G + u_2 Q = R$ holds identically, where $u_1 = z s^{-1} \bmod n$ and $u_2 = r s^{-1} \bmod n$.
2. **Short-$s$ Anomaly (`185` Leading Zero Bits):**
   - $s$ occupies only `9` significant bytes (`71` bits, `23` leading zero bytes). Under uniform random nonce generation, $\Pr[s < 2^{71}] \approx 2^{-185}$, proving $s$ was **intentionally constructed** rather than produced by standard RFC 6979 signing.
   - Exact prime factorization of $s$ (verified via deterministic Miller-Rabin):
     $$s = 1861 \times 65099 \times 13937592646231$$
3. **Affine Nonce/Key Relation:**
   - Every valid ECDSA signature imposes the single linear congruence
     $$k \equiv u_1 + u_2 d \pmod n$$
     on the unknown pair $(k, d) \in \mathbb{Z}_n^2$.
   - If an auxiliary linear relation $k \equiv a d + b \pmod n$ holds with $a \not\equiv u_2 \pmod n$, then $d \equiv (b - u_1)(u_2 - a)^{-1} \pmod n$ is uniquely determined (self-tested in [`analyze.py`](analyze.py) strictly on a synthetic toy key).
   - Without an additional constraint (or a second signature / side-channel bound), a single signature leaves $(k, d)$ on a 1-D affine line of size $n$ (and the corresponding 2-D hidden-number lattice has determinant $n \approx 2^{256}$, so small-$s$ alone does not reduce the discrete-log hardness of $d$ unless $k$ itself is biased or constrained).

## Verification

```bash
python3 puzzles/phy-challenge-ecc/analyze.py
```
