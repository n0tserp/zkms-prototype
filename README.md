# zkms-prototype

> **Zero-Knowledge Message Service** – A **prototype** demonstrating how to prove knowledge of a secret message using zk-SNARKs, **without ever transmitting the message**.

## A n0tserp project
**Status**: **Prototype / Educational**  
**Tech**: Python 3.12+, Circom, Groth16, Flask, snarkjs

---

## What It Does

- **Client**: Has a secret message → generates a **cryptographic proof** that they know it.
- **Server**: Receives **only the proof + commitment** → verifies it → stores proof of existence.
- **Result**: **No one ever sees the message**, but anyone can verify the proof.

> **Use Cases**: Anonymous whistleblowing, sealed-bid auctions, private feedback, time-locked secrets.

---

## Architecture
```

[Client] → (ZK Proof + Commit) → [Flask API] → Verify → Store Commit  
     ↑                                 ↓  
  Never sent                        Public audit trail  

```


- **Circuit**: `zkms/circuit.circom` – SHA256 commitment check
- **Prover**: `zkms/prover.py` – Generates Groth16 proof
- **Verifier**: `zkms/verifier.py` – Validates proof
- **API**: `zkms/api.py` – REST endpoint

---

## Demo

```bash
# 1. Start server
python -m zkms.api

# 2. Send secret
python examples/client_demo.py
```

Output
```
Secret: "The merger is a fraud"
Commit: a1b2c3d4...
Proof size: 287 chars
Server: {'status': 'accepted', 'commit': 'a1b2c3d4...'}
```
---

## Setup

```
git clone https://github.com/n0tserp/zkms-prototype.git
cd zkms-prototype
pip install -e .
bash scripts/setup_circuit.sh   # compiles circuit + trusted setup
```

---

## Run
```
python -m zkms.api
python examples/client_demo.py
```

---

## Project Structure
```
zkms/
├── circuit.circom
├── prover.py
├── verifier.py
├── api.py
└── utils.py
```

---

## Security Notes

- Prototype – not audited
- Uses Groth16 with trusted setup
- For production: PLONK, MPC setup, formal audit

---

## Roadmap

| Feature                     | Status  |
|-----------------------------|---------|
| PLONK (no trusted setup)    | Planned |
| WASM proving (browser)      | Planned |
| On-chain storage (L2)       | Planned |
| End-to-end encryption       | Planned |

---

## Contributing
Pull requests welcome! Focus:
- Docker support
- CI/CD
- React frontend

---

## License
MIT © 2025 n0tserp

---

***Built to showcase zero-knowledge engineering. Not for production use.***


---

