import os
import hashlib
from pysnark.runtime import Priv, Pub, setup

def prove_message(message: str, salt: int | None = None) -> dict:
    if salt is None:
        salt = int.from_bytes(os.urandom(4), 'big')
    msg_bytes = message.encode()[:32].ljust(32, b'\x00')
    msg_ints = list(msg_bytes)

    commit = hashlib.sha256(msg_bytes + salt.to_bytes(32, 'big')).digest()
    commit_int = int.from_bytes(commit, 'big')

    with setup("circuit_0000.zkey"):
        for b in msg_ints:
            Priv(b)
        Priv(salt)
        Pub(commit_int)
        proof = Priv.prove()

    return {
        "commit": commit.hex(),
        "proof": proof,
        "salt": salt,
        "message": message  # demo only
    }