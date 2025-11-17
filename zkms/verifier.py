import json
from pysnark.runtime import setup

def verify_proof(commit_hex: str, proof: dict) -> bool:
    commit_int = int.from_bytes(bytes.fromhex(commit_hex), 'big')
    with open("verification_key.json") as f:
        vk = json.load(f)
    return setup.verify(vk, proof, [commit_int])