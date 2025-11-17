#!/usr/bin/env bash
set -e

echo "Setting up ZK circuit..."

if ! command -v circom &> /dev/null; then
    echo "Installing circom..."
    curl -L https://github.com/iden3/circom/releases/download/v2.1.5/circom-linux-amd64 -o circom
    chmod +x circom
    sudo mv circom /usr/local/bin/
fi

circom ../zkms/circuit.circom --r1cs --wasm --sym -o .
snarkjs groth16 setup circuit.r1cs powersOfTau28_pto.ptau circuit_0000.zkey
snarkjs groth16 export verificationkey circuit_0000.zkey verification_key.json

echo "Setup complete!"