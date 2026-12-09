window.READINESS = {
  "checked": "2026-12-04",
  "statusRules": {
    "live": "users can sign on mainnet",
    "in_progress": "test network or partly live",
    "planned": "announced",
    "research": "undecided",
    "not_established": "unconfirmed"
  },
  "orderRule": "The first seven are in an order I chose. The rest follow by the date shown: live first, then targets, then the rest.",
  "chains": [
    {
      "id": "starknet",
      "assets": {"kind": "none", "label": "Falcon accounts: demo", "text": "Falcon signatures are live as a demo; standard accounts still sign with ECDSA."},
      "name": "Starknet",
      "ticker": "STRK",
      "status": "in_progress",
      "headline": "Hash-based proofs live, PQ L1 testnet within 45 days",
      "fullKind": "target",
      "fullDate": "2027-03-31",
      "fullPrecision": "quarter",
      "fullLabel": "Q1 2027 (L1 target)",
      "now": "Starknet's proofs are hash-based, and hash-based cryptography is quantum safe by default: quantum computers can't break hash functions the way they break elliptic curves. Falcon signatures are live as a demo, and standard accounts still sign with ECDSA.",
      "missing": "Q1 2027, when the new hash-based L1 is targeted.",
      "links": [
        {
          "title": "Starknet post-quantum status and 2027 target",
          "url": "https://quantum.starkware.co/"
        },
        {
          "title": "Starknet L1 plan",
          "url": "https://www.starknet.io/L1/"
        },
        {
          "title": "Is Starknet post-quantum secure?",
          "url": "https://starkware.co/blog/is-starknet-post-quantum-secure/"
        },
        {
          "title": "Independent Falcon demo (s2morrow)",
          "url": "https://www.s2morrow.xyz/"
        }
      ],
      "accent": "PQ L1 testnet within 45 days",
      "scheme": {
        "type": "hash",
        "label": "HASH-BASED PROOFS"
      }
    },
    {
      "id": "zcash",
      "assets": {"kind": "target", "date": "2026-12-31", "precision": "month", "label": "December 2026", "text": "Zakura plans Bonsai signatures for the transparent pool, targeted for December 2026."},
      "name": "Zcash",
      "ticker": "ZEC",
      "status": "planned",
      "headline": "Zakura: Bonsai signatures within weeks",
      "fullKind": "target",
      "fullDate": "2027-06-30",
      "fullPrecision": "half_year",
      "fullLabel": "By Q1/Q2 2027",
      "now": "Zakura plans Bonsai signatures for the transparent pool, targeted for December 2026.",
      "missing": "By Q1/Q2 2027.",
      "links": [
        {
          "title": "Zcash on X",
          "url": "https://x.com/Zcash/status/2128435273877049768"
        },
        {
          "title": "Zakura on X",
          "url": "https://x.com/ZakuraZcash/status/2128393029845450819"
        }
      ]
    },
    {
      "id": "miden",
      "assets": {"kind": "live", "label": "Essentially now*", "text": "Miden is essentially already post-quantum; its interop layer depends on other chains."},
      "name": "Miden",
      "ticker": "",
      "status": "in_progress",
      "headline": "Essentially post-quantum already, with an asterisk",
      "fullKind": "target",
      "fullDate": "2027-03-31",
      "fullPrecision": "quarter",
      "fullLabel": "Q1 2027*",
      "now": "Miden is essentially already post-quantum, but its interop layer depends on other chains' post-quantum capacity.",
      "missing": "Q1 2027, with an asterisk: the interop layer depends on other chains being post-quantum.",
      "links": [
        {
          "title": "Miden on X: 2027 Q1, with an asterisk",
          "url": "https://x.com/zkGaylord"
        }
      ]
    },
    {
      "id": "near",
      "assets": {"kind": "live", "label": "Signing live", "text": "Post-quantum signing is already supported."},
      "name": "NEAR",
      "ticker": "NEAR",
      "status": "live",
      "headline": "Already supports PQ signing",
      "fullKind": "target",
      "fullDate": "2027-12-31",
      "fullPrecision": "year",
      "fullLabel": "End of 2027",
      "now": "Post-quantum signing is already supported.",
      "missing": "End of 2027.",
      "links": [
        {
          "title": "NEAR quantum-safe roadmap",
          "url": "https://www.near.org/blog/near-quantum-safe-roadmap"
        },
        {
          "title": "NEAR on X",
          "url": "https://x.com/NEARProtocol/status/2128513023568441829"
        }
      ]
    },
    {
      "id": "solana",
      "assets": {"kind": "target", "date": "2027-03-31", "precision": "month", "label": "By 31 March 2027", "text": "Post-quantum asset security on mainnet by 31 March 2027, before consensus follows."},
      "name": "Solana",
      "ticker": "SOL",
      "status": "planned",
      "headline": "PQ asset security by 31 March 2027",
      "fullKind": "target",
      "fullDate": "2027-12-31",
      "fullPrecision": "year",
      "fullLabel": "End of 2027",
      "now": "Post-quantum asset security on mainnet by 31 March 2027.",
      "missing": "End of 2027, when consensus follows.",
      "links": [
        {
          "title": "Solana post-quantum plan",
          "url": "https://solana.com/news/solana-is-going-post-quantum"
        }
      ]
    },
    {
      "id": "ethereum",
      "assets": {"kind": "none", "label": "Smart wallets can move first", "text": "Smart contract wallets can migrate to post-quantum signatures earlier than, and independently of, the protocol."},
      "name": "Ethereum",
      "ticker": "ETH",
      "status": "planned",
      "headline": "EF goal: 2027, full roadmap: 2029",
      "fullKind": "target",
      "fullDate": "2029-12-31",
      "fullPrecision": "month",
      "fullLabel": "December 2029",
      "milestone": { "date": "2027-12-31", "label": "End of 2027 upgrade" },
      "now": "Justin Drake says \"Ethereum will be PQAI in months\". The Ethereum Foundation's goal is the end of 2027.",
      "missing": "December 2029 on the full roadmap.",
      "links": [
        {
          "title": "Ethereum roadmap (lists 2029 for full protection)",
          "url": "https://ethereum.org/roadmap/security/quantum-resistance/"
        },
        {
          "title": "Ethereum Foundation on X, 2 Dec 2026",
          "url": "https://x.com/ethereumfndn/status/2128199550837948711"
        }
      ]
    },
    {
      "id": "bitcoin",
      "assets": {"kind": "none", "label": "Via PQSB, once audited", "text": "If PQSB or a variant of it is audited and found secure, most BTC could move to quantum-safe scripts without the chain upgrading."},
      "name": "Bitcoin",
      "ticker": "BTC",
      "status": "planned",
      "headline": "Draft proposals by end of January 2027",
      "fullKind": "none",
      "fullDate": null,
      "fullPrecision": null,
      "fullLabel": "No date",
      "now": "Nine developers made post-quantum signatures their top priority.",
      "missing": "No date.",
      "links": [
        {
          "title": "Nine developers' joint statement",
          "url": "https://delvingbitcoin.org/t/joint-statement-on-post-quantum-signature-prioritization/3166"
        }
      ]
    },
    {
      "id": "bnb",
      "assets": {"kind": "none", "label": "Smart wallets can move first", "text": "An EVM chain: smart contract wallets can migrate earlier than the protocol."},
      "name": "BNB Chain",
      "ticker": "BNB",
      "status": "planned",
      "headline": "Four-phase roadmap, testnet tools first",
      "fullKind": "none",
      "fullDate": null,
      "fullPrecision": null,
      "fullLabel": "No date",
      "now": "A four-phase roadmap, with the first tools on testnet.",
      "missing": "No mainnet date.",
      "links": [
        {
          "title": "BNB Chain post-quantum roadmap",
          "url": "https://www.bnbchain.org/en/blog/bnb-chains-next-steps-in-post-quantum-security"
        },
        {
          "title": "BEP-736 draft precompiles",
          "url": "https://github.com/bnb-chain/BEPs/blob/master/BEPs/BEP-736.md"
        }
      ]
    },
    {
      "id": "xrpl",
      "name": "XRP Ledger",
      "ticker": "XRP",
      "status": "planned",
      "headline": "Top priority for 2027, says Garlinghouse",
      "fullKind": "target",
      "fullDate": "2028-12-31",
      "fullPrecision": "year",
      "fullLabel": "No later than 2028",
      "now": "Ripple CEO Brad Garlinghouse calls quantum-safe XRP a top priority for 2027.",
      "missing": "No later than 2028.",
      "links": [
        {
          "title": "Ripple post-quantum roadmap",
          "url": "https://ripple.com/insights/post-quantum-readiness-on-the-xrp-ledger/"
        },
        {
          "title": "Ripple CEO on X",
          "url": "https://x.com/bgarlinghouse/status/2128639787938492692"
        }
      ]
    },
    {
      "id": "cardano",
      "name": "Cardano",
      "ticker": "ADA",
      "status": "planned",
      "headline": "Migration roadmap: verify old, sign new",
      "fullKind": "none",
      "fullDate": null,
      "fullPrecision": null,
      "fullLabel": "No date",
      "now": "Charles Hoskinson published a migration roadmap: \"verify old, sign new\".",
      "missing": "No layer has a date.",
      "links": [
        {
          "title": "Cardano roadmap",
          "url": "https://cardano.org/roadmap/"
        },
        {
          "title": "Hoskinson on X",
          "url": "https://x.com/IOHK_Charles/status/2128512885680701484"
        }
      ]
    },
    {
      "id": "avalanche",
      "assets": {"kind": "none", "label": "Smart wallets can move first", "text": "The C-Chain runs the EVM: smart contract wallets can migrate earlier than the protocol."},
      "name": "Avalanche",
      "ticker": "AVAX",
      "status": "planned",
      "headline": "P-Chain and X-Chain signatures first",
      "fullKind": "none",
      "fullDate": null,
      "fullPrecision": null,
      "fullLabel": "No date",
      "now": "Emin Gün Sirer says the work is being accelerated.",
      "missing": "No proposal or date for any layer.",
      "links": [
        {
          "title": "Ava Labs CEO on X",
          "url": "https://x.com/el33th4xor/status/2128527396370280708"
        },
        {
          "title": "Avalanche on X",
          "url": "https://x.com/avax/status/2128528401921355813"
        }
      ]
    },
    {
      "id": "sui",
      "assets": {"kind": "target", "date": "2027-03-31", "precision": "quarter", "label": "Q1 2027", "text": "ML-DSA signing for accounts in Q1 2027, with key rotation that keeps the address."},
      "name": "Sui",
      "ticker": "SUI",
      "status": "planned",
      "headline": "ML-DSA accounts in Q1 2027",
      "fullKind": "none",
      "fullDate": null,
      "fullPrecision": null,
      "fullLabel": "No date",
      "now": "Key rotation without changing address, and ML-DSA signing for accounts in Q1 2027.",
      "missing": "Validator signatures have no plan.",
      "links": [
        {
          "title": "Making Sui Quantum Ready",
          "url": "https://www.sui.io/blog/making-sui-quantum-ready"
        },
        {
          "title": "Sui on X",
          "url": "https://x.com/SuiNetwork/status/2128493434516210163"
        }
      ]
    },
    {
      "id": "hyperliquid",
      "name": "Hyperliquid",
      "ticker": "HYPE",
      "status": "planned",
      "headline": "Technical proposal in Q1 2027",
      "fullKind": "none",
      "fullDate": null,
      "fullPrecision": null,
      "fullLabel": "No date",
      "now": "Called a top priority: a proposal in Q1 2027, then testnet and mainnet.",
      "missing": "No mainnet date.",
      "links": [
        {
          "title": "Hyperliquid on X",
          "url": "https://x.com/HyperliquidX/status/2128757622732197970"
        }
      ]
    },
    {
      "id": "polygon",
      "assets": {"kind": "none", "label": "Devnet; smart wallets first", "text": "Post-quantum signatures are on devnet, and as an EVM chain its smart contract wallets can migrate earlier than the protocol."},
      "name": "Polygon",
      "ticker": "POL",
      "status": "in_progress",
      "headline": "PQ signatures live on devnet",
      "fullKind": "none",
      "fullDate": null,
      "fullPrecision": null,
      "fullLabel": "No date",
      "now": "Post-quantum signatures are live on devnet, with testnet next.",
      "missing": "No mainnet date.",
      "links": [
        {
          "title": "Polygon post-quantum readiness",
          "url": "https://polygon.technology/blog/polygon-post-quantum-readiness"
        },
        {
          "title": "Polygon on X",
          "url": "https://x.com/0xPolygon/status/2128574733054566784"
        }
      ]
    },
    {
      "id": "tempo",
      "name": "Tempo",
      "ticker": "",
      "status": "planned",
      "headline": "Post-quantum secure in Q1 2027",
      "fullKind": "target",
      "fullDate": "2027-03-31",
      "fullPrecision": "quarter",
      "fullLabel": "Q1 2027",
      "now": "Tempo targets post-quantum security in Q1 2027.",
      "missing": "Q1 2027.",
      "links": [
        {
          "title": "Tempo post-quantum plan",
          "url": "https://tempo.com/blog/tempo-is-going-post-quantum/"
        },
        {
          "title": "Tempo on X",
          "url": "https://x.com/tempo/status/2128644104443789496"
        }
      ]
    },
    {
      "id": "stacks",
      "assets": {"kind": "target", "date": "2027-04-30", "precision": "month", "label": "April 2027", "text": "Protected block production and assets are targeted for April 2027."},
      "name": "Stacks",
      "ticker": "STX",
      "status": "planned",
      "headline": "Next major upgrades in April 2027",
      "fullKind": "target",
      "fullDate": "2027-12-31",
      "fullPrecision": "half_year",
      "fullLabel": "H2 2027",
      "now": "The next major upgrades are targeted for April 2027.",
      "missing": "Second half of 2027.",
      "links": [
        {
          "title": "Stacks post-quantum roadmap",
          "url": "https://www.stacks.co/blog/next-on-the-stacks-pq-roadmap-protected-block-production-and-assets-by-april-2027"
        },
        {
          "title": "Stacks on X",
          "url": "https://x.com/Stacks/status/2128647489397920221"
        }
      ]
    },
    {
      "id": "celestia",
      "name": "Celestia",
      "ticker": "TIA",
      "status": "planned",
      "headline": "ML-DSA signatures planned",
      "fullKind": "none",
      "fullDate": null,
      "fullPrecision": null,
      "fullLabel": "No date",
      "now": "The migration is being brought forward, with ML-DSA signatures planned.",
      "missing": "Accounts are undated, and validator keys have no plan.",
      "links": [
        {
          "title": "Celestia post-quantum roadmap",
          "url": "https://blog.celestia.org/celestias-transition-to-post-quantum-cryptography/"
        },
        {
          "title": "Celestia on X",
          "url": "https://x.com/celestia/status/2128866970636624084"
        }
      ]
    },
    {
      "id": "bittensor",
      "assets": {"kind": "live", "label": "Accounts live", "text": "Quantum-resistant accounts are live."},
      "name": "Bittensor",
      "ticker": "TAO",
      "status": "live",
      "headline": "Quantum-resistant accounts live",
      "fullKind": "none",
      "fullDate": null,
      "fullPrecision": null,
      "fullLabel": "No date",
      "now": "Quantum-resistant accounts are live.",
      "missing": "Validator consensus has no date.",
      "links": [
        {
          "title": "Bittensor Release 487",
          "url": "https://www.bittensor.com/releases/v487-upgrade"
        },
        {
          "title": "Opentensor Foundation on X",
          "url": "https://x.com/opentensor/status/2128791793793909058"
        }
      ]
    },
    {
      "id": "zama",
      "name": "Zama",
      "ticker": "ZAMA",
      "status": "planned",
      "headline": "Urgent parts targeted for Q1 2027",
      "fullKind": "target",
      "fullDate": "2029-12-31",
      "fullPrecision": "month",
      "fullLabel": "December 2029 (with Ethereum)",
      "now": "Urgent parts of the roadmap are targeted for Q1 2027.",
      "missing": "December 2029, because it settles on Ethereum.",
      "links": [
        {
          "title": "Zama post-quantum roadmap",
          "url": "https://www.zama.org/post/zamas-post-quantum-roadmap"
        },
        {
          "title": "Zama on X",
          "url": "https://x.com/zama/status/2128877370782220360"
        }
      ]
    }
  ]
};
