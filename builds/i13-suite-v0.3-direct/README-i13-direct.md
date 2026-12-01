# I-13 Suite v0.3 — Direct WASM Emitter

Open `i13-suite-v0.3-direct-wasm.html` directly in a modern browser. It is a standalone artifact with no server, compiler, package, or network dependency.

The original v0.3 parser, AST lowerer, fixed-record virtual ISA, Cortex gates, native VM, memory model, function calls, returns, aliases, branching, and recursion remain intact. The former Base64 loader is replaced by a deterministic WebAssembly section emitter.

At startup the page:

1. Emits the native module byte by byte.
2. validates it with `WebAssembly.validate`.
3. calculates SHA-256.
4. compares it to the known v0.3 native-module digest.
5. instantiates the verified bytes.
6. runs the original eight-program regression lab.

Run the independent artifact verifier with:

```sh
node verify-i13-direct.js
```

Regenerate the HTML from the saved v0.3 source with:

```sh
node build-i13-direct.js
```

---
## v0+1 · 2026-12-01 · added to the trunk

v0 above and every v0 file are kept byte-for-byte as built.

**Audit of v0 (LIT, run headless in Node 22):**
- Emitted module matches the v0.3 digest `5295b80d…4b7d`. It is 8,505 bytes, validates, and has 11 sections, 31 exports and 0 imports.
- Lab result 8/8 PASS. The sample program gives `a=7 b=15 total=22`.
- Known-bad inputs all make noise:
  - `1/0` raises DIV_ZERO
  - an undeclared assign is rejected by the compiler
  - runaway recursion raises CALL_DEPTH
  - flipping one module byte breaks the sha256 match

**Fault found in v0:** `build-i13-direct.js` inserts the ISA Ledger nav button after a `◇` Test Lab button, but the page's button is `✓`. The replace silently missed, so the ISA Ledger view exists in v0 with no way to reach it. `i13-suite-v0.3-direct-wasm.v0+1.html` adds the one button, and nothing else changes.

**Scope note (AMBER):** the in-page "direct emitter" re-emits the known v0.3 module section by section from stored bytes. The module's `producers` section says it was compiled by clang 17. It is a lineage-locked replay, not code generated from I-13. `wasm.js` is a real general emitter (Node-only, uses `Buffer`), but the page doesn't use it.

**Verify from the repo alone:** `node verify-headless.js i13-suite-v0.3-direct-wasm.v0+1.html`
`verify-i13-direct.js` still needs `i13-download/i13-suite-v0.3.html`, which isn't in this repo.
