# EVM Contract War Games (Offline CTF Reproductions)

Minimal, self-contained offline reproductions of canonical smart-contract security challenges (OpenZeppelin Ethernaut & Damn Vulnerable DeFi). Strictly local execution — zero mainnet/testnet broadcasts or live wallet interaction.

## Challenges

| Challenge | Vulnerability Class | Verification |
| :--- | :--- | :--- |
| [Ethernaut 01 · Fallback](ethernaut-01-fallback/README.md) | Unprotected `receive()` ownership escalation | Local Python 3 state-machine proof ([`exploit.py`](ethernaut-01-fallback/exploit.py)) + Foundry test ([`FallbackExploit.t.sol`](ethernaut-01-fallback/FallbackExploit.t.sol)) |
