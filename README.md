# HKDF-SHA-256

Declare the local `hkdf` path in the consumer's Kamotsu dependencies. Kamotsu
resolves `hmac` and `sha2` transitively. `derive(salt, ikm, info, output)`
fills the caller's exact output slice. An empty salt represents absent salt.
For separate stages, `extract` returns a 32-byte pseudorandom key and `expand`
accepts a pseudorandom key of at least 32 bytes. Output can contain 0 through
8,160 bytes. Both length refusals preserve the destination.

Run the public [RFC 5869 vectors](https://www.rfc-editor.org/rfc/rfc5869.html#appendix-A)
and the independent Rust comparison from the package directory.

```sh
kamotsu test --native
cargo fetch --locked --manifest-path conformance/Cargo.toml
python3 conformance/compare.py --kamotsu "$(command -v kamotsu)"
```

The comparison runs offline after the locked crates are cached. It compares two
HMAC tags, extraction and two expansions in the interpreter and checked native
build. The native build also compares all 255 output blocks at the RFC limit.
On hosts outside the current arm64 macOS target, run `test` and select
`--backend interpreter` for the comparison. The test-only Rust workspace
pins `hmac` and `hkdf` 0.13.0 and `sha2` 0.11.1.

These tests use public vectors and bounded buffers. Compiled timing behavior,
key erasure, Iroha protocol integration and release proofs remain unqualified.

## Use with Kamotsu

This [Makoto](https://github.com/soramitsu/makoto) source library uses the package name `hkdf`. With a matching Kamotsu toolchain on your path, run these commands from a directory for sibling checkouts.

```sh
git clone https://github.com/soramitsu/makoto-hmac.git hmac
git clone https://github.com/soramitsu/makoto-sha2.git sha2
git clone https://github.com/soramitsu/makoto-hkdf.git hkdf
kamotsu --package hkdf check
kamotsu --package hkdf test
```

A sibling application can import the package from its `Kamotsu.toml`.

```toml
[dependencies]
hkdf = { path = "../hkdf" }
```

## License

[Apache License 2.0](LICENSE).
