from zkms.prover import prove_message

def test_prove():
    result = prove_message("test")
    assert len(result["commit"]) == 64