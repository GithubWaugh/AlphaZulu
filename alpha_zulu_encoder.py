# coding -*- utf-8 -*-
import pathlib

def load_correspondence(filename=None):
    """Load key:value pairs from a file with lines formatted as "KEY : VALUE".

    Returns a dict mapping keys to values. Lines starting with # or empty lines are ignored.
    """
    
    if filename is None:    
        filename = "alphabet_France"
    filename += ".txt"

    here = pathlib.Path(__file__).resolve().parent
    filename = here / filename

    mapping = {}
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if ":" not in line:
                continue
            key, value = line.split(":", 1)
            mapping[key.strip()] = value.strip()
    return mapping

def decode(encoded_string, mapping):
    """Decode an encoded string using the provided mapping.

    If a key is not found in the mapping,
    it is left unchanged.
    """
    decoded_parts = []
    for word in encoded_string.split():
        for i in range(0, len(word)):
            key = word[i]
            if key in mapping:
                decoded_parts.append(mapping[key])
    return " ".join(decoded_parts)

if __name__ == "__main__":
    d = load_correspondence("alphabet_US")
    liste = ["FMD", "CRI", "LOP", "PAT", "FIE", "CEB"]

    for item in liste:
        print(f"{item} -> {decode(item, d)}")

