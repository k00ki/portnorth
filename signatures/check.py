import json, sys, urllib.request
from securesystemslib.dsse import Envelope
from securesystemslib.signer import Key

def get(name):
    with urllib.request.urlopen(f"{site}/signatures/{name}.json") as answer:
        return json.load(answer)

site, record = sys.argv[1:]
keys = [Key.from_dict(k["keyid"], {n: k[n] for n in ("keytype", "scheme", "keyval")})
        for k in get("keys")["keys"] if k["state"] != "withdrawn"]
envelope = Envelope.from_dict(get(record))
for kind in ("ml-dsa", "ed25519"):  # stops with an error if one of the two does not fit
    envelope.verify([k for k in keys if k.keytype == kind], 1)
print("Both signatures are valid.")
print(json.dumps(json.loads(envelope.payload), indent=1, ensure_ascii=False))
