from zkms.prover import prove_message
import requests

secret = "The merger is a fraud!"
print(f"Secret: {secret}")

result = prove_message(secret)
print(f"Commit: {result['commit']}")
print(f"Proof size: {len(str(result['proof']))} chars")

resp = requests.post("http://localhost:5000/submit", json={
    "commit": result["commit"],
    "proof": result["proof"]
})
print("Server:", resp.json())