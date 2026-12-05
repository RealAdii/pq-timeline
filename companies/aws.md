# Is AWS quantum safe?

AWS has post-quantum cryptography live for customers. Post-quantum key exchange on major services.

- Status: Live (customers can use it now)
- Date: Live
- Covers: Key exchange and signatures
- Who can stop it: One company
- Type: Cloud and web
- In short: PQ key exchange on major services
- Checked: 2026-12-04

## What is live now

Several AWS services offer hybrid ML-KEM key exchange, and KMS and Private CA support ML-DSA signatures. TLS session authentication still uses classical signatures.

## What is next

Post-quantum session checks, with no date given.

## Sources

- [AWS post-quantum cryptography](https://aws.amazon.com/security/post-quantum-cryptography/)
- [AWS post-quantum confidentiality readiness](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)

Last updated: 2026-12-04
Page: https://pqailivestatus.com/companies/aws/
From the post-quantum readiness tracker at https://pqailivestatus.com/, a personal project by Adithya (https://x.com/adiihq).
