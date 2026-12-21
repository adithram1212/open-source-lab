"""Task 2: How Git Names Your Files."""
import hashlib
import sys


def blob_hash(content: bytes) -> str:
    """Return the 40-character id that Git gives a file holding these bytes."""

    header = b"blob " + str(len(content)).encode() + b"\x00"
    data = header + content

    return hashlib.sha1(data).hexdigest()


def tree_hash(files: dict) -> str:
    """Return the id that Git gives a folder holding these files."""

    entries = []

    for name in sorted(files, key=lambda n: n.encode()):
        content = files[name]
        blob_id = blob_hash(content)
        blob_bytes = bytes.fromhex(blob_id)

        entry = (
            b"100644 " +
            name.encode() +
            b"\x00" +
            blob_bytes
        )

        entries.append(entry)

    tree_content = b"".join(entries)
    header = b"tree " + str(len(tree_content)).encode() + b"\x00"

    return hashlib.sha1(header + tree_content).hexdigest()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python3 git_hash.py FILE [FILE ...]")
        sys.exit(1)

    files = {}

    for path in sys.argv[1:]:
        with open(path, "rb") as f:
            files[path] = f.read()

        print(blob_hash(files[path]), path)

    print("Tree hash:", tree_hash(files))
