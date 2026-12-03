"""Compare local Makoto imports against Iroha's pinned Rust crates on public inputs."""

import argparse
import subprocess
from pathlib import Path


HERE = Path(__file__).resolve().parent


def run(directory: Path, *command) -> list[bytes]:
    return subprocess.run(command, cwd=directory, check=True, stdout=subprocess.PIPE).stdout.splitlines()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kamotsu", type=Path, default=HERE.parents[2] / "target/debug/kamotsu")
    parser.add_argument("--backend", choices=("both", "interpreter", "native"), default="both")
    args = parser.parse_args()
    kamotsu = args.kamotsu.resolve()
    rust = run(HERE, "cargo", "run", "--locked", "--offline", "--quiet")
    if [len(row.split()) for row in rust] != [32, 32, 32, 65, 32, 8160]:
        raise ValueError("Rust reference returned an unexpected set of vectors")
    if args.backend in ("both", "interpreter"):
        if run(HERE, kamotsu, "run") != rust[:5]:
            raise ValueError("Makoto interpreter disagrees with Rust")
        print("Interpreter matched both HMAC tags, extraction and two expansions.", flush=True)
    if args.backend in ("both", "native"):
        run(HERE, kamotsu, "build")
        if run(HERE, HERE / "target/debug/kdf_vectors") != rust[:5]:
            raise ValueError("Checked native vectors disagree with Rust")
        maximum = HERE / "maximum"
        run(maximum, kamotsu, "build")
        if run(maximum, maximum / "target/debug/kdf_maximum") != rust[5:]:
            raise ValueError("Maximum HKDF expansion disagrees with Rust")
        print("Checked native output matched all six vectors, including all 8,160 bytes.")


if __name__ == "__main__":
    main()
