"""Offline, standard-library reference verifier and exact staged materializer."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath

BUNDLE = Path(__file__).resolve().parent
REFERENCE = BUNDLE / "source"

def sha(data):
    return hashlib.sha256(data).hexdigest()

def path_in(root, relative):
    path = PurePosixPath(relative)
    if path.is_absolute() or any(x in {".", ".."} or ":" in x or "\\" in x for x in path.parts):
        raise ValueError(f"Invalid manifest path {relative}")
    actual = root.joinpath(*path.parts)
    if actual.resolve() != actual or not actual.is_relative_to(root):
        raise ValueError(f"Path escapes or resolves differently from the requested root: {relative}")
    return actual

def records(stage):
    manifest = json.loads((BUNDLE / "manifest.json").read_text(encoding="utf-8"))
    rows = manifest["files"]
    if stage == "all":
        return manifest, rows
    if stage not in manifest["stages"]:
        raise ValueError("Unknown stage " + stage)
    return manifest, [r for r in rows if r["stage"] <= stage]

def check(path, entry):
    if not path.is_file():
        raise ValueError("Missing " + entry["path"])
    data = path.read_bytes()
    if len(data) != entry["bytes"] or sha(data) != entry["sha256"]:
        raise ValueError("Content differs " + entry["path"])
    return data

def verify_reference():
    manifest, rows = records("all")
    assert len(rows) == len({r["path"] for r in rows}) == 119
    canonical = sorted((r for r in rows if r["scope"] == "canonical"), key=lambda r: r["path"])
    assert len(canonical) == 112
    actual = {p.relative_to(REFERENCE).as_posix() for p in REFERENCE.rglob("*") if p.is_file()}
    if actual != {r["path"] for r in rows}:
        raise ValueError("Reference file inventory differs from the manifest")
    by_path = {r["path"]: check(path_in(REFERENCE, r["path"]), r) for r in rows}
    def normalized(raw):
        return (raw.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n").rstrip("\n") + "\n").encode()
    actual_fingerprint = sha(b"\0".join(r["path"].encode() + b"\0" + normalized(by_path[r["path"]]) for r in canonical))
    if actual_fingerprint != manifest["canonical_sha256"]:
        raise ValueError("Canonical fingerprint differs")
    return by_path

def target_inventory(root):
    result = set()
    for entry in root.rglob("*"):
        rel = entry.relative_to(root).as_posix()
        path_in(root, rel)
        if entry.is_file():
            result.add(rel)
    return result

def stage_target(raw_target, stage, mode, payload):
    given = raw_target.absolute()
    root = given.resolve()
    if given != root or root == BUNDLE or root in BUNDLE.parents or BUNDLE in root.parents:
        raise ValueError("Use a separate, exact staging directory outside the bundle")
    if mode == "materialize":
        root.mkdir(parents=True, exist_ok=True)
    if not root.is_dir():
        raise ValueError("Missing staging directory")
    _, cumulative = records(stage)
    actual = target_inventory(root)
    required = {r["path"] for r in cumulative}
    if actual - required:
        raise ValueError("Unexpected files in staging: " + ", ".join(sorted(actual-required)))
    for r in cumulative:
        if r["path"] in actual:
            check(path_in(root, r["path"]), r)
    owned = [r for r in cumulative if stage == "all" or r["stage"] == stage]
    previous = required - {r["path"] for r in owned}
    if previous - actual:
        raise ValueError("Complete earlier stages first")
    if mode == "materialize":
        for r in owned:
            if r["path"] in actual:
                continue
            path = path_in(root, r["path"])
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as handle:
                handle.write(payload[r["path"]])
    if target_inventory(root) != required:
        raise ValueError("Target inventory does not match the requested stage")
    for r in cumulative:
        check(path_in(root, r["path"]), r)
    print(f"{mode}: {stage}, {len(cumulative)} exact files")

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("mode", choices=("verify", "materialize", "audit"))
    cli.add_argument("--stage")
    cli.add_argument("--target", type=Path)
    args = cli.parse_args()
    payload = verify_reference()
    if args.mode == "verify":
        if args.stage or args.target:
            cli.error("verify takes no target or stage")
        print("Verified 112 canonical and 7 reviewed companion files")
    else:
        if not args.target or not args.stage:
            cli.error("audit and materialize require --target and --stage")
        if args.mode == "materialize" and args.stage == "all":
            cli.error("materialize requires M01 through M12")
        stage_target(args.target, args.stage, args.mode, payload)

if __name__ == "__main__":
    main()
