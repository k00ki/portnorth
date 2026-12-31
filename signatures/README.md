# Public keys of PortNorth's test records

A second copy of the public keys at <https://portnorth.ai/signatures/keys.json>, kept in a different place. If the two
differ, do not trust the signatures until we explain the difference here.

Each published record carries two signatures, ML-DSA-65 (FIPS 204, post-quantum) and Ed25519, and both must fit.

```bash
pip install "securesystemslib>=1.6" "cryptography>=48"
python check.py https://portnorth.ai pn-1001
```

`check.py` reads the keys from the website. To use this copy, compare the two files first.

A signature shows that a record is ours and unchanged. It does not show that a tool is safe or does its job. The dates
are our own statement. Details: <https://portnorth.ai/pages/signature>
