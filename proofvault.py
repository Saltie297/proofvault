import hashlib
import sys

def hash_file(filename):
    """Generate SHA-256 hash of a file"""
    sha256 = hashlib.sha256()
    with open(filename, "rb") as f:
        for block in iter(lambda: f.read(4096), b""):
            sha256.update(block)
    return sha256.hexdigest()

def hash_text(text):
    """Generate SHA-256 hash of a text string"""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage:")
        print("  python proofvault.py file <filename>")
        print("  python proofvault.py text <your_text>")
        sys.exit(1)

    mode = sys.argv[1]
    value = sys.argv[2]

    if mode == "file":
        print("File hash:", hash_file(value))
    elif mode == "text":
        print("Text hash:", hash_text(value))
    else:
        print("Invalid mode. Use 'file' or 'text'.")
