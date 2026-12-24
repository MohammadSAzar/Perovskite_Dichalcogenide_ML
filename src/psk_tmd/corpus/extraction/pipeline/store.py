"""Local, single-writer content-addressed development artifacts."""
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile

from .contracts import digest


def encode(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=False, allow_nan=False,
                       separators=(",", ":")) + "\n").encode()


def publish(path: Path, data: bytes):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if path.read_bytes() != data:
            raise ValueError(f"immutable artifact mismatch: {path.name}")
        return
    with NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    tmp = Path(handle.name)
    if tmp.read_bytes() != data:
        raise IOError("incomplete artifact")
    tmp.rename(path)


def partition(root, key, build):
    """Reuse only the discovery partition. Rebind and recheck all guards."""
    marker = root / "commits" / (key + ".json")
    if marker.exists():
        meta = json.loads(marker.read_bytes())
        if meta["key"] != key:
            raise ValueError("foreign discovery commit")
        sha = meta["sha256"]
        if not isinstance(sha, str) or len(sha) != 64 or set(sha) - set("0123456789abcdef"):
            raise ValueError("invalid digest")
        data = (root / "objects" / (sha + ".json")).read_bytes()
        if digest(data) != sha:
            raise ValueError("corrupt discovery partition")
        return json.loads(data), "reused"
    result = build()
    data = encode(result)
    sha = digest(data)
    publish(root / "objects" / (sha + ".json"), data)
    publish(marker, encode(dict(key=key, sha256=sha)))
    return result, "processed"
