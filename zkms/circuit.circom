pragma circom 2.0.0;

template MessageProof() {
    signal input message[32];
    signal input salt;
    signal input commit;

    component hash = Sha256(288);
    for (var i = 0; i < 32; i++) {
        hash.in[i] <== message[i];
    }
    hash.in[256] <== salt;

    commit === hash.out[0];
}

component main = MessageProof();