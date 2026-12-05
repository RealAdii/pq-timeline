window.INFRA = {
  "checked": "2026-12-04",
  "items": [
    {
      "id": "cloudflare",
      "name": "Cloudflare",
      "category": ["cloud-web"],
      "headline": "PQ key exchange live since October 2022",
      "status": "live",
      "headlineKind": "live",
      "sortDate": "2022-10-31",
      "datePrecision": "month",
      "dateLabel": "October 2022",
      "protects": "BOTH",
      "now": "Compatible visitors can use hybrid key exchange with Cloudflare. Post-quantum authentication is available from Cloudflare to configured origins. Visitor-facing certificates remain classical.",
      "next": "Fully post-quantum in 2027.",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Cloudflare post-quantum plan for 2027",
          "url": "https://blog.cloudflare.com/project-quantum-leap/"
        },
        {
          "title": "Cloudflare post-quantum cryptography docs",
          "url": "https://developers.cloudflare.com/ssl/post-quantum-cryptography/"
        }
      ]
    },
    {
      "id": "aws",
      "name": "AWS",
      "category": ["cloud-web"],
      "headline": "PQ key exchange on major services",
      "status": "live",
      "headlineKind": "live",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "Live",
      "protects": "BOTH",
      "now": "Several AWS services offer hybrid ML-KEM key exchange, and KMS and Private CA support ML-DSA signatures. TLS session authentication still uses classical signatures.",
      "next": "Post-quantum session checks, with no date given.",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "AWS post-quantum cryptography",
          "url": "https://aws.amazon.com/security/post-quantum-cryptography/"
        },
        {
          "title": "AWS post-quantum confidentiality readiness",
          "url": "https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/"
        }
      ]
    },
    {
      "id": "google-cloud",
      "name": "Google Cloud",
      "category": ["cloud-web"],
      "headline": "PQ key exchange default since October 2026",
      "status": "live",
      "headlineKind": "live",
      "sortDate": "2026-10-31",
      "datePrecision": "month",
      "dateLabel": "October 2026",
      "protects": "BOTH",
      "now": "Supported load balancers default to hybrid key exchange on the client-facing leg. Cloud KMS offers ML-DSA and SLH-DSA signing keys.",
      "next": "Full post-quantum readiness by 2029; some physical parts may take longer.",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Google Cloud post-quantum roadmap",
          "url": "https://cloud.google.com/blog/products/identity-security/pqc-in-plaintext-google-clouds-post-quantum-cryptography-roadmap"
        },
        {
          "title": "Post-quantum TLS on Google Cloud load balancers",
          "url": "https://docs.cloud.google.com/load-balancing/docs/post-quantum-tls"
        }
      ]
    },
    {
      "id": "azure",
      "name": "Microsoft Azure",
      "category": ["cloud-web"],
      "headline": "PQ key exchange on Front Door",
      "status": "live",
      "headlineKind": "live",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "Live",
      "protects": "KEY EXCHANGE",
      "now": "Front Door offers post-quantum key exchange by default, only between the visitor and Microsoft; certificates do not change.",
      "next": "Products and services moved to post-quantum cryptography by 2029.",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Azure Front Door TLS key exchange policy",
          "url": "https://learn.microsoft.com/en-us/azure/frontdoor/tls-key-exchange-policy"
        },
        {
          "title": "Microsoft quantum-safe timeline",
          "url": "https://www.microsoft.com/en-us/security/blog/2026/06/30/microsoft-advances-quantum-safe-security-as-the-risk-timeline-shifts/"
        }
      ]
    },
    {
      "id": "akamai",
      "name": "Akamai",
      "category": ["cloud-web"],
      "headline": "PQ key exchange live since August 2026",
      "status": "live",
      "headlineKind": "live",
      "sortDate": "2026-08-12",
      "datePrecision": "day",
      "dateLabel": "12 August 2026",
      "protects": "KEY EXCHANGE",
      "now": "Post-quantum key exchange is on by default for visitors; customers must turn it on for their own servers, and certificates are not post-quantum yet.",
      "next": "Post-quantum certificates, with no date given.",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "What Akamai has deployed",
          "url": "https://www.akamai.com/blog/security/post-quantum-readiness-akamai-deployment"
        },
        {
          "title": "Akamai end-to-end post-quantum availability",
          "url": "https://www.akamai.com/blog/security/future-proofing-internet-akamai-achieves-end-to-end-pqc"
        }
      ]
    },
    {
      "id": "fastly",
      "name": "Fastly",
      "category": ["cloud-web"],
      "headline": "PQ key exchange live since April 2025",
      "status": "live",
      "headlineKind": "live",
      "sortDate": "2025-04-30",
      "datePrecision": "month",
      "dateLabel": "April 2025",
      "protects": "KEY EXCHANGE",
      "now": "Post-quantum key exchange is already on for most customers; it does not change certificates.",
      "next": "Post-quantum certificates, with no date given.",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Fastly end-to-end post-quantum key exchange",
          "url": "https://www.fastly.com/blog/post-quantum-key-exchange-origins"
        },
        {
          "title": "Fastly on X",
          "url": "https://x.com/fastly/status/2128622159408828578"
        }
      ]
    },
    {
      "id": "apple",
      "name": "Apple",
      "category": ["big-tech"],
      "headline": "PQ iMessage and web connections live",
      "status": "live",
      "headlineKind": "live",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "Live",
      "protects": "KEY EXCHANGE",
      "now": "iMessage and secure connections use post-quantum key exchange; iMessage still checks senders with classical signatures.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "iMessage with PQ3",
          "url": "https://security.apple.com/blog/imessage-pq3/"
        },
        {
          "title": "Quantum-secure encryption in TLS",
          "url": "https://support.apple.com/en-us/122756"
        }
      ]
    },
    {
      "id": "google-chrome-android",
      "name": "Google Chrome and Android",
      "category": ["big-tech"],
      "headline": "PQ key exchange on by default",
      "status": "live",
      "headlineKind": "live",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "Live",
      "protects": "BOTH",
      "now": "Chrome uses post-quantum key exchange by default on desktop and mobile, and some Android 17 devices can make post-quantum signatures; public website certificates are not post-quantum.",
      "next": "Post-quantum website certificates, expected very early in 2027.",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Chrome turns it on for mobile",
          "url": "https://chromium.googlesource.com/chromium/src/+/ed1a8b05afa0cd16e9aa7e7c9b64041f8575f463"
        },
        {
          "title": "Android 17 release",
          "url": "https://developer.android.com/blog/posts/android-17-is-here"
        }
      ]
    },
    {
      "id": "firefox",
      "name": "Mozilla Firefox",
      "category": ["cloud-web"],
      "headline": "PQ key exchange live since October 2024",
      "status": "live",
      "headlineKind": "live",
      "sortDate": "2024-10-31",
      "datePrecision": "month",
      "dateLabel": "October 2024",
      "protects": "BOTH",
      "now": "Firefox supports post-quantum key exchange; post-quantum certificates work only in private networks, not on public websites.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Accelerating our post-quantum transition",
          "url": "https://blog.mozilla.org/en/mozilla/post-quantum-transition/"
        },
        {
          "title": "Post-quantum key agreement policy",
          "url": "https://firefox-admin-docs.mozilla.org/reference/policies/postquantumkeyagreementenabled/"
        }
      ]
    },
    {
      "id": "signal",
      "name": "Signal",
      "category": ["messaging"],
      "headline": "PQ key exchange live since September 2023",
      "status": "live",
      "headlineKind": "live",
      "sortDate": "2023-09-30",
      "datePrecision": "month",
      "dateLabel": "September 2023",
      "protects": "KEY EXCHANGE",
      "now": "New chats start with a post-quantum key exchange, and protection for ongoing chats is rolling out; identity checks are still classical.",
      "next": "Required for every chat once all apps support it, with no date given.",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Post-quantum key exchange in Signal",
          "url": "https://signal.org/blog/pqxdh/"
        },
        {
          "title": "Signal Protocol and Post-Quantum Ratchets",
          "url": "https://signal.org/blog/spqr/"
        }
      ]
    },
    {
      "id": "whatsapp",
      "name": "WhatsApp",
      "category": ["messaging"],
      "headline": "No public post-quantum plan found",
      "status": "no_public_plan",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "No post-quantum plan was found on its website or X account.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "WhatsApp Security",
          "url": "https://www.whatsapp.com/security/"
        }
      ]
    },
    {
      "id": "openssh",
      "name": "OpenSSH",
      "category": ["other"],
      "headline": "PQ key exchange default since April 2025",
      "status": "live",
      "headlineKind": "live",
      "sortDate": "2025-04-09",
      "datePrecision": "day",
      "dateLabel": "9 April 2025",
      "protects": "BOTH",
      "now": "Post-quantum key exchange is the default; post-quantum signatures are available, but need new keys.",
      "next": "No date given",
      "control": "NO SINGLE OPERATOR",
      "links": [
        {
          "title": "OpenSSH 10.0 release notes",
          "url": "https://www.openssh.com/txt/release-10.0"
        },
        {
          "title": "OpenSSH 10.6 release notes",
          "url": "https://www.openssh.com/txt/release-10.6"
        }
      ]
    },
    {
      "id": "coinbase",
      "name": "Coinbase",
      "category": ["exchange", "custodian"],
      "headline": "PQ signing for custody being built",
      "status": "planned",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "SIGNATURES PLANNED",
      "now": "Coinbase is building post-quantum signing for the assets it holds; customers cannot use it yet.",
      "next": "A first signing system, with no calendar date given.",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "What Coinbase is doing to prepare",
          "url": "https://www.coinbase.com/blog/what-coinbase-is-doing-to-prepare-for-post-quantum-cryptography"
        },
        {
          "title": "Coinbase on X, 3 December 2026",
          "url": "https://x.com/coinbase/status/2128549192666693724"
        }
      ]
    },
    {
      "id": "binance",
      "name": "Binance",
      "category": ["exchange"],
      "headline": "Speeding up its post-quantum roadmap",
      "status": "planned",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "Binance says it is reviewing its cryptography and speeding up its roadmap; nothing is available to customers yet.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Five questions, answered by the CSO",
          "url": "https://www.binance.com/en/blog/security/481198116691472177"
        },
        {
          "title": "Binance on X, 3 December 2026",
          "url": "https://x.com/binance/status/2128504202355761224"
        }
      ]
    },
    {
      "id": "kraken",
      "name": "Kraken",
      "category": ["exchange"],
      "headline": "Preparing its own systems",
      "status": "planned",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "Kraken says it is preparing its systems for post-quantum cryptography; nothing is available to customers yet.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Kraken on X, 3 December 2026",
          "url": "https://x.com/krakenfx/status/2128536259115020656"
        },
        {
          "title": "Official X accounts",
          "url": "https://support.kraken.com/articles/201351886-how-to-follow-kraken-on-social-media"
        }
      ]
    },
    {
      "id": "okx",
      "name": "OKX",
      "category": ["exchange", "wallet"],
      "headline": "Preparing its exchange and wallet",
      "status": "planned",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "OKX says it is preparing its systems; nothing is available to customers yet.",
      "next": "On 3 December 2026 its founder said internal upgrades could come over the next couple of months.",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "OKX on X, 3 December 2026",
          "url": "https://x.com/okx/status/2128482595793228191"
        },
        {
          "title": "OKX founder on X, 3 December 2026",
          "url": "https://x.com/star_okx/status/2128445307180790004"
        }
      ]
    },
    {
      "id": "bybit",
      "name": "Bybit",
      "category": ["exchange"],
      "headline": "No public post-quantum plan found",
      "status": "no_public_plan",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "No post-quantum plan was found on its website or X account.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Bybit deposit security",
          "url": "https://www.bybit.com/en/help-center/article/Bybit-Deposit-FAQ?category=baebca76b0264476c4"
        },
        {
          "title": "Official X account",
          "url": "https://www.bybit.com/en/promo/global/communities"
        }
      ]
    },
    {
      "id": "upbit",
      "name": "Upbit",
      "category": ["exchange"],
      "headline": "No public post-quantum plan found",
      "status": "no_public_plan",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "No post-quantum plan was found on its website or X account.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Upbit",
          "url": "https://upbit.com/"
        },
        {
          "title": "Official social accounts",
          "url": "https://support.upbit.com/hc/ko/articles/49617343307289"
        }
      ]
    },
    {
      "id": "fireblocks",
      "name": "Fireblocks",
      "category": ["custodian"],
      "headline": "PQ key exchange being built",
      "status": "in_progress",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "BOTH PLANNED",
      "now": "Post-quantum key exchange and signing are being built; neither is part of the platform yet.",
      "next": "On 3 December 2026 it said it aims to deliver post-quantum key exchange within weeks.",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Fireblocks on the NSA guidance",
          "url": "https://www.fireblocks.com/blog/nsa-post-quantum-guidance"
        },
        {
          "title": "Post-Quantum Bitcoin",
          "url": "https://www.fireblocks.com/blog/post-quantum-bitcoin-pqb-launch"
        }
      ]
    },
    {
      "id": "bitgo",
      "name": "BitGo",
      "category": ["custodian"],
      "headline": "PQ signing in testing",
      "status": "in_progress",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "Clients can check how exposed their Bitcoin is; post-quantum signing is still being tested.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Quantum-risk tools for Bitcoin wallets",
          "url": "https://www.bitgo.com/resources/blog/bitgo-adds-new-quantum-risk-management-capabilities-for-bitcoin-wallets/"
        },
        {
          "title": "What the quantum threat means",
          "url": "https://www.bitgo.com/resources/blog/can-quantum-computers-break-bitcoin/"
        }
      ]
    },
    {
      "id": "anchorage",
      "name": "Anchorage Digital",
      "category": ["custodian"],
      "headline": "Stored keys are PQ, signing is not",
      "status": "in_progress",
      "headlineKind": "live",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "Partly live",
      "protects": "KEY EXCHANGE",
      "now": "Stored client keys and internal connections use post-quantum cryptography; client transactions are not signed with it.",
      "next": "Post-quantum signing when networks support it, with no date given.",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Post-quantum preparedness strategy",
          "url": "https://www.anchorage.com/press-room/anchorage-digital-outlines-industry-leading-post-quantum-compute-preparedness-strategy"
        },
        {
          "title": "Anchorage on X",
          "url": "https://x.com/Anchorage/status/2128507591651152366"
        }
      ]
    },
    {
      "id": "safe",
      "name": "Safe",
      "category": ["wallet"],
      "headline": "Accounts can change signer, no PQ date",
      "status": "research",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "Safe says preparation is underway; it has not shipped post-quantum signatures.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Safe at Devcon 8",
          "url": "https://safe.global/blog/defending-ethereum-safe-at-devcon-8-in-mumbai"
        },
        {
          "title": "ERC-4337 and future authentication",
          "url": "https://docs.safe.global/advanced/erc-4337/overview"
        }
      ]
    },
    {
      "id": "turnkey",
      "name": "Turnkey",
      "category": ["wallet"],
      "headline": "Not post-quantum today",
      "status": "research",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "SIGNATURES PLANNED",
      "now": "Turnkey signs with elliptic curves because the networks it supports require them.",
      "next": "Post-quantum signing as networks add it, with no date given.",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "How Turnkey is preparing",
          "url": "https://www.turnkey.com/blog/quantum-computing-bitcoin-security"
        },
        {
          "title": "What Turnkey is",
          "url": "https://www.turnkey.com/what-is-turnkey"
        }
      ]
    },
    {
      "id": "metamask",
      "name": "MetaMask",
      "category": ["wallet"],
      "headline": "Preparing for post-quantum, no date",
      "status": "planned",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "MetaMask is reviewing its cryptography and preparing updates; nothing has shipped.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "MetaMask on X",
          "url": "https://x.com/MetaMask/status/2128559051202277696"
        }
      ]
    },
    {
      "id": "ledger",
      "name": "Ledger",
      "category": ["wallet"],
      "headline": "PQ chips and secure channel in 2027",
      "status": "in_progress",
      "headlineKind": "target",
      "sortDate": "2027-12-31",
      "datePrecision": "year",
      "dateLabel": "2027",
      "protects": "BOTH PLANNED",
      "now": "Developers can try experimental post-quantum tools; normal transactions are not signed with them.",
      "next": "Post-quantum hardware and a post-quantum secure channel in 2027.",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "What Ledger is doing on post-quantum cryptography",
          "url": "https://www.ledger.com/blog-preparing-post-quantum-cryptography"
        },
        {
          "title": "Ledger on X",
          "url": "https://x.com/Ledger/status/2128790453776531899"
        }
      ]
    },
    {
      "id": "trezor",
      "name": "Trezor",
      "category": ["wallet"],
      "headline": "PQ firmware checks on Safe 7",
      "status": "live",
      "headlineKind": "live",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "Live",
      "protects": "SIGNATURES",
      "now": "Safe 7 uses post-quantum signatures, alongside classical ones, to check its own firmware and device; this does not protect coins until blockchains upgrade.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "What quantum-ready means",
          "url": "https://trezor.io/guides/trezor-devices/trezor-fundamentals/what-does-quantum-ready-mean"
        },
        {
          "title": "Safe 7 quantum choices",
          "url": "https://trezor.io/guides/trezor-devices/trezor-safe-7/going-quantum-our-choices-for-trezor-safe-7-s-quantum-readiness"
        }
      ]
    },
    {
      "id": "phantom",
      "name": "Phantom",
      "category": ["wallet"],
      "headline": "No public post-quantum plan found",
      "status": "no_public_plan",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "No post-quantum plan was found on its website or X account.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Security tips for Phantom users",
          "url": "https://help.phantom.com/articles/13515761228051"
        },
        {
          "title": "Phantom terms",
          "url": "https://phantom.com/terms"
        }
      ]
    },
    {
      "id": "trust-wallet",
      "name": "Trust Wallet",
      "category": ["wallet"],
      "headline": "Aligning with chain roadmaps, no date",
      "status": "research",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "Trust Wallet says it is working with Solana and BNB Chain on their post-quantum plans; it has none of its own yet.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Trust Wallet on Solana",
          "url": "https://x.com/TrustWallet/status/2128787890045915385"
        },
        {
          "title": "Trust Wallet on BNB Chain",
          "url": "https://x.com/TrustWallet/status/2128522656567734451"
        }
      ]
    },
    {
      "id": "ready",
      "name": "Ready",
      "category": ["wallet"],
      "headline": "No public post-quantum plan found",
      "status": "no_public_plan",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "No post-quantum plan was found on its website or X account.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Ready X",
          "url": "https://www.ready.co/ready-x"
        }
      ]
    },
    {
      "id": "circle",
      "name": "Circle",
      "category": ["payments"],
      "headline": "Arc can check PQ signatures",
      "status": "in_progress",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "SIGNATURES",
      "now": "Apps on Arc, Circle's blockchain, can check post-quantum signatures; transactions are still signed with ECDSA.",
      "next": "Post-quantum transaction signing, with no date given.",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Arc post-quantum security",
          "url": "https://docs.arc.io/arc/concepts/post-quantum-security"
        },
        {
          "title": "Arc mainnet launch",
          "url": "https://www.circle.com/pressroom/circle-launches-arc-mainnet-an-economic-operating-system-for-the-internet"
        }
      ]
    },
    {
      "id": "tether",
      "name": "Tether",
      "category": ["payments"],
      "headline": "No public post-quantum plan found",
      "status": "no_public_plan",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "No post-quantum plan was found on its website or X account.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "QVAC announcement",
          "url": "https://tether.io/news/tether-announces-qvac-its-upcoming-development-platform-for-infinite-and-ubiquitous-intelligence-deploying-and-evolving-ai-agents-on-user-devices-not-big-tech-data-centers/"
        },
        {
          "title": "USD₮ freezes in 2026",
          "url": "https://tether.io/news/tether-has-supported-nearly-550-million-in-iran-linked-usdt-freezes-as-u-s-expands-sanctions-campaign/"
        }
      ]
    },
    {
      "id": "visa",
      "name": "Visa",
      "category": ["payments"],
      "headline": "Researching quantum-safe payments",
      "status": "research",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "Visa is researching post-quantum payments; nothing is available to customers yet.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Visa research areas",
          "url": "https://usa.visa.com/about-visa/visa-research/research-areas.html"
        },
        {
          "title": "Quantum era stablecoin paper",
          "url": "https://corporate.visa.com/content/dam/VCOM/corporate/solutions/documents/preparing-stablecoins-for-quantum-era.pdf"
        }
      ]
    },
    {
      "id": "mastercard",
      "name": "Mastercard",
      "category": ["payments"],
      "headline": "Advises others, no date of its own",
      "status": "research",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "Mastercard advises other companies on post-quantum plans; it has not said its own payments use post-quantum cryptography.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Quantum Advisory Practice",
          "url": "https://www.mastercard.com/us/en/news-and-trends/press/2026/november/quantum-readiness-post-quantum-cybersecurity.html"
        },
        {
          "title": "Payload encryption",
          "url": "https://developer.mastercard.com/platform/documentation/security-and-authentication/securing-sensitive-data-using-payload-encryption/"
        }
      ]
    },
    {
      "id": "stripe",
      "name": "Stripe",
      "category": ["payments"],
      "headline": "PQ key exchange by 31 December 2026",
      "status": "in_progress",
      "headlineKind": "target",
      "sortDate": "2026-12-31",
      "datePrecision": "day",
      "dateLabel": "31 December 2026",
      "protects": "KEY EXCHANGE PLANNED",
      "now": "Many internal systems already use post-quantum cryptography; the customer dashboard and API do not yet.",
      "next": "Post-quantum key exchange on the dashboard and API by 31 December 2026.",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Stripe on post-quantum cryptography",
          "url": "https://stripe.com/blog/pqc"
        }
      ]
    },
    {
      "id": "swift",
      "name": "Swift",
      "category": ["bank"],
      "headline": "PQ work underway, no date",
      "status": "in_progress",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "Swift has added post-quantum support to its developer kit and started work on core services.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Securing trust in the quantum era",
          "url": "https://www.swift.com/insights/perspectives/securing-trust-quantum-era-why-financial-industry-must-prepare-together"
        },
        {
          "title": "Release 7.9",
          "url": "https://www.swift.com/interfaces-and-integration/release-79"
        }
      ]
    },
    {
      "id": "chainlink",
      "name": "Chainlink",
      "category": ["infra"],
      "headline": "No public post-quantum plan found",
      "status": "no_public_plan",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "No post-quantum plan for Chainlink's own signatures was found on its website or X account.",
      "next": "No date given",
      "control": "COUNCIL OR MULTISIG",
      "links": [
        {
          "title": "Quantum-safe cryptography",
          "url": "https://chain.link/article/quantum-safe-cryptography"
        },
        {
          "title": "CCIP overview",
          "url": "https://docs.chain.link/ccip/overview"
        }
      ]
    },
    {
      "id": "layerzero",
      "name": "LayerZero",
      "category": ["infra"],
      "headline": "Zero guardians sign with ML-DSA, CTO says",
      "status": "in_progress",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "SIGNATURES",
      "now": "LayerZero's CTO says Zero guardians sign with ML-DSA. LayerZero V2's cross-chain verifier reference uses ECDSA.",
      "next": "The CTO describes post-quantum upgrades for Zero consensus, Atlas and the EVM, with no activation date.",
      "control": "NO SINGLE OPERATOR",
      "links": [
        {
          "title": "Hash-based proving for Jolt Pro",
          "url": "https://layerzero.network/blog/hash-based-proving-jolt-pro"
        },
        {
          "title": "CTO on the January target",
          "url": "https://x.com/ryanzarick/status/2128638404460224780"
        }
      ]
    },
    {
      "id": "wormhole",
      "name": "Wormhole",
      "category": ["infra"],
      "headline": "No public post-quantum plan found",
      "status": "no_public_plan",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "No post-quantum plan was found on its website or X account.",
      "next": "No date given",
      "control": "COUNCIL OR MULTISIG",
      "links": [
        {
          "title": "Protocol security",
          "url": "https://wormhole.com/docs/protocol/security/"
        },
        {
          "title": "Platform security",
          "url": "https://wormhole.com/platform/security"
        }
      ]
    },
    {
      "id": "infura",
      "name": "Infura",
      "category": ["infra"],
      "headline": "No public post-quantum plan found",
      "status": "no_public_plan",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "No post-quantum plan was found on its website or X account.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Infura documentation",
          "url": "https://docs.infura.io/"
        },
        {
          "title": "Infura",
          "url": "https://www.infura.io/"
        }
      ]
    },
    {
      "id": "alchemy",
      "name": "Alchemy",
      "category": ["infra"],
      "headline": "PQ key exchange on some services",
      "status": "in_progress",
      "headlineKind": "live",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "Partly live",
      "protects": "KEY EXCHANGE",
      "now": "Post-quantum key exchange covers its dashboard, sign-in and app APIs; other services and wallet signatures are not covered yet.",
      "next": "More services and post-quantum wallet signing, with no date given.",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "How Alchemy is preparing for post-quantum cryptography",
          "url": "https://www.alchemy.com/blog/alchemy-post-quantum-cryptography"
        },
        {
          "title": "Alchemy on X",
          "url": "https://x.com/Alchemy/status/2123445042195099873"
        }
      ]
    },
    {
      "id": "quicknode",
      "name": "QuickNode",
      "category": ["infra"],
      "headline": "No public post-quantum plan found",
      "status": "no_public_plan",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "No post-quantum plan for its own service was found on its website or X account.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Security at Quicknode",
          "url": "https://www.quicknode.com/security"
        },
        {
          "title": "Building financial applications on Arc",
          "url": "https://www.quicknode.com/blog/building-financial-applications-on-arc"
        }
      ]
    },
    {
      "id": "lido",
      "name": "Lido",
      "category": ["infra"],
      "headline": "Backs Ethereum's 2027 goal",
      "status": "planned",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "Follows Ethereum",
      "protects": "SIGNATURES PLANNED",
      "now": "Validator keys are not post-quantum yet.",
      "next": "Move validators to post-quantum signatures on the timeline Ethereum sets.",
      "control": "COUNCIL OR MULTISIG",
      "links": [
        {
          "title": "Lido on X",
          "url": "https://x.com/LidoFinance/status/2128764672279273754"
        },
        {
          "title": "GOOSE-4: Lido DAO goals for 2027",
          "url": "https://research.lido.fi/t/goose-4-lido-dao-goals-for-2027/12236"
        }
      ]
    },
    {
      "id": "eigenlayer",
      "name": "EigenLayer",
      "category": ["infra"],
      "headline": "Public research, no migration plan",
      "status": "research",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "EigenCloud, which builds it, has published research but no post-quantum plan for EigenLayer.",
      "next": "No date given",
      "control": "COUNCIL OR MULTISIG",
      "links": [
        {
          "title": "EigenCloud on X",
          "url": "https://x.com/eigencloud/status/2113691682109804779"
        },
        {
          "title": "EigenLayer",
          "url": "https://www.eigenlayer.xyz/"
        }
      ]
    },
    {
      "id": "lets-encrypt",
      "name": "Let's Encrypt",
      "category": ["cloud-web"],
      "headline": "PQ certificates aimed for February 2027",
      "status": "planned",
      "headlineKind": "target",
      "sortDate": "2027-02-28",
      "datePrecision": "month",
      "dateLabel": "Early February 2027",
      "protects": "SIGNATURES PLANNED",
      "now": "Its certificates are still classical.",
      "next": "Post-quantum certificates, aimed for early February 2027.",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Cryptographic algorithm plans",
          "url": "https://letsencrypt.org/2026/12/03/crypto-algorithms"
        },
        {
          "title": "Post-quantum certificate plan",
          "url": "https://letsencrypt.org/2026/06/03/pq-certs"
        }
      ]
    },
    {
      "id": "digicert",
      "name": "DigiCert",
      "category": ["cloud-web"],
      "headline": "PQ private certificates available",
      "status": "in_progress",
      "headlineKind": "target",
      "sortDate": "2029-12-31",
      "datePrecision": "year",
      "dateLabel": "2029",
      "protects": "BOTH",
      "now": "Customers can issue private post-quantum certificates; public ones are not available yet.",
      "next": "Core systems moved to post-quantum cryptography by 2029.",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "2029 migration plan",
          "url": "https://www.digicert.com/blog/digicert-post-quantum-infrastructure-migration-plan"
        },
        {
          "title": "PQC product documentation",
          "url": "https://docs.digicert.com/en/platform-overview/understand-the-digicert-one-platform/digicert-solutions-for-post-quantum-computing.html"
        }
      ]
    },
    {
      "id": "thales",
      "name": "Thales",
      "category": ["other"],
      "headline": "PQ hardware available",
      "status": "live",
      "headlineKind": "live",
      "sortDate": "2026-08-04",
      "datePrecision": "day",
      "dateLabel": "4 August 2026",
      "protects": "BOTH",
      "now": "Luna hardware that protects keys supports post-quantum key exchange and signatures; its latest model is still being certified.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Luna 8 launch",
          "url": "https://cpl.thalesgroup.com/about-us/newsroom/luna-8-thales-builds-cryptographic-security-ai-pqc-age"
        },
        {
          "title": "Luna 8 product page",
          "url": "https://cpl.thalesgroup.com/encryption/hardware-security-modules/network-hsms"
        }
      ]
    },
    {
      "id": "yubico",
      "name": "Yubico",
      "category": ["other"],
      "headline": "PQ YubiKey in public beta",
      "status": "in_progress",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "BOTH",
      "now": "A test YubiKey supports post-quantum signatures and key exchange; it is not for production use.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "PQC beta program",
          "url": "https://www.yubico.com/pqc-beta-program/"
        },
        {
          "title": "Yubico on X",
          "url": "https://x.com/Yubico/status/2118072051978158099"
        }
      ]
    },
    {
      "id": "okta",
      "name": "Okta",
      "category": ["other"],
      "headline": "PQ key exchange being built",
      "status": "planned",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "KEY EXCHANGE PLANNED",
      "now": "Okta says it is building post-quantum key exchange; it is not available yet.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Okta response, 3 Dec 2026",
          "url": "https://sec.okta.com/articles/2026/12/Oktas-response-to-the-2-December-joint-statement-on-post-quantum-cryptography/"
        },
        {
          "title": "Two-phase PQC roadmap",
          "url": "https://www.okta.com/blog/product-innovation/quantum-computing-identity-security-risks/"
        }
      ]
    },
    {
      "id": "1password",
      "name": "1Password",
      "category": ["other"],
      "headline": "PQ connections live since September 2026",
      "status": "live",
      "headlineKind": "live",
      "sortDate": "2026-09-21",
      "datePrecision": "day",
      "dateLabel": "21 September 2026",
      "protects": "BOTH",
      "now": "Its apps support post-quantum key exchange; post-quantum passkeys work only with websites and devices that support them.",
      "next": "No date given",
      "control": "ONE COMPANY",
      "links": [
        {
          "title": "Post-quantum TLS",
          "url": "https://1password.com/blog/post-quantum-tls-without-code-changes"
        },
        {
          "title": "ML-DSA passkeys",
          "url": "https://1password.com/blog/post-quantum-passkeys"
        }
      ]
    },
    {
      "id": "succinct",
      "name": "Succinct",
      "category": ["infra"],
      "headline": "Next version aims to be hash-based",
      "status": "planned",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "Proofs checked on-chain are not post-quantum yet.",
      "next": "A new version based on standard hashes, with no date given.",
      "control": "COUNCIL OR MULTISIG",
      "links": [
        {
          "title": "SP1 security model",
          "url": "https://docs.succinct.xyz/docs/sp1/security/security-model"
        },
        {
          "title": "VEIL",
          "url": "https://blog.succinct.xyz/veil/"
        }
      ]
    },
    {
      "id": "risc-zero",
      "name": "RISC Zero",
      "category": ["infra"],
      "headline": "Proofs are PQ, on-chain checks are not",
      "status": "in_progress",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "NOT STATED",
      "now": "Its core proofs are post-quantum; the version checked on blockchains is not.",
      "next": "No date given",
      "control": "COUNCIL OR MULTISIG",
      "links": [
        {
          "title": "Cryptographic security model",
          "url": "https://dev.risczero.com/api/security-model"
        },
        {
          "title": "Verifier contracts",
          "url": "https://dev.risczero.com/api/blockchain-integration/contracts/verifier"
        }
      ]
    },
    {
      "id": "espresso",
      "name": "Espresso",
      "category": ["infra"],
      "headline": "PQ consensus on mainnet in Q1 2027",
      "status": "planned",
      "headlineKind": "target",
      "sortDate": "2027-03-31",
      "datePrecision": "quarter",
      "dateLabel": "Q1 2027",
      "protects": "SIGNATURES PLANNED",
      "now": "Its live consensus is not post-quantum.",
      "next": "Post-quantum consensus on mainnet in Q1 2027.",
      "control": "NO SINGLE OPERATOR",
      "links": [
        {
          "title": "Hash-based consensus plan",
          "url": "https://x.com/EspressoSys/status/2127874764891201961"
        },
        {
          "title": "Who runs Espresso",
          "url": "https://www.espressosys.com/faq"
        }
      ]
    },
    {
      "id": "openzeppelin",
      "name": "OpenZeppelin",
      "category": ["infra"],
      "headline": "Experimental PQ accounts, not audited",
      "status": "in_progress",
      "headlineKind": "none",
      "sortDate": null,
      "datePrecision": null,
      "dateLabel": "No date",
      "protects": "SIGNATURES",
      "now": "Developers can try experimental post-quantum accounts for Starknet; they are not audited.",
      "next": "No date given",
      "control": "NOT STATED",
      "links": [
        {
          "title": "Starknet PQ verifiers",
          "url": "https://github.com/OpenZeppelin/cairo-pq-verifiers"
        },
        {
          "title": "Signature verification challenge",
          "url": "https://x.com/OpenZeppelin/status/2115787527600931135"
        }
      ]
    }
  ]
};
