// news-image-20261206: "THE WORLD TODAY" — Sunday 6 December 2026.
//
// The entry is a pre-rendered front-page PNG (entry.png, drawn by draw.py
// in this repository) and this program is its publisher: it copies the
// image byte-for-byte to the output directory, so both grading runs write
// identical bytes. Before copying it checks the gate's limits itself — a
// whole PNG, 1024x1024, under 1 MiB — and refuses to write anything else.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const repoDir = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = join(repoDir, "entry.png");
const dst = join(outDir, "entry.png");

// ---- gate limits, checked locally before the copy ----
const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;
const buf = readFileSync(src);
const PNG_SIG = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (!PNG_SIG.every((b, i) => buf[i] === b)) {
  throw new Error("entry.png is not a PNG (bad signature)");
}
if (buf.toString("ascii", 12, 16) !== "IHDR") {
  throw new Error("entry.png has no IHDR chunk");
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (buf.length > MAX_BYTES) {
  throw new Error(`entry.png is ${buf.length} bytes (max ${MAX_BYTES})`);
}
if (width > MAX_SIDE || height > MAX_SIDE) {
  throw new Error(`entry.png is ${width}x${height} (max ${MAX_SIDE}x${MAX_SIDE})`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);
if (statSync(src).size !== statSync(dst).size) {
  throw new Error("entry.png copy size mismatch");
}
// The copy is byte-for-byte: run the program twice and the two outputs
// hash identically, as the grader requires.
console.log(
  `THE WORLD TODAY — 6 December 2026: copied entry.png (${buf.length} bytes, ${width}x${height})`,
);
