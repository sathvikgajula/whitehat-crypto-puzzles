# Ethernaut Level 1 · Fallback (Offline Exploit Reproduction)

## Vulnerability Analysis

In [`Fallback.sol`](Fallback.sol), `contribute()` enforces `msg.value < 0.001 ether`, making it impractical to overtake the deployer's initial `1000 ether` contribution through `contribute()` alone. However, the `receive()` fallback function unconditionally reassigns `owner = msg.sender` whenever two weak conditions hold:

```solidity
receive() external payable {
    require(msg.value > 0 && contributions[msg.sender] > 0);
    owner = msg.sender;
}
```

## 3-Step Exploit Sequence

1. Call `contribute{value: 1 wei}()` so `contributions[attacker] == 1 wei > 0`.
2. Send `1 wei` to the contract with empty calldata, invoking `receive()` and escalating `owner = attacker`.
3. Call `withdraw()` as the new `owner` to drain the entire contract balance to `0`.

## Verification

- **Standalone Python 3 EVM state-machine proof (runs anywhere):**
  ```bash
  python3 puzzles/evm-ctf/ethernaut-01-fallback/exploit.py
  ```
- **Foundry test (when `forge` is available):**
  ```bash
  forge test --match-path puzzles/evm-ctf/ethernaut-01-fallback/FallbackExploit.t.sol -vv
  ```
