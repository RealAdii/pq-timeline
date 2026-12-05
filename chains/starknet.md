# Is Starknet quantum safe?

Not fully yet. Starknet is targeted to be fully post-quantum in Q1 2027 (L1 target). Post-quantum work is on a test network or partly live.

- Status: In progress (test network or partly live)
- Fully post-quantum: Q1 2027 (L1 target)
- In short: Hash-based proofs live, PQ L1 testnet within 45 days
- Checked: 2026-12-04

## What is live now

Starknet's proofs are hash-based, and hash-based cryptography is quantum safe by default: quantum computers can't break hash functions the way they break elliptic curves. Falcon signatures are live as a demo, and standard accounts still sign with ECDSA.

## When Starknet is fully post-quantum

Q1 2027, when the new hash-based L1 is targeted.

## Sources

- [Starknet post-quantum status and 2027 target](https://quantum.starkware.co/)
- [Starknet L1 plan](https://www.starknet.io/L1/)
- [Is Starknet post-quantum secure?](https://starkware.co/blog/is-starknet-post-quantum-secure/)
- [Independent Falcon demo (s2morrow)](https://www.s2morrow.xyz/)

Last updated: 2026-12-04
Page: https://pqailivestatus.com/chains/starknet/
From the post-quantum readiness tracker at https://pqailivestatus.com/, a personal project by Adithya (https://x.com/adiihq).
