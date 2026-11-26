// The Day in Six Frames — Wednesday, 25 November 2026
// Entry for make.fun competition news-image-20261125 ("Sum up 25 November's
// world news in one image"). A six-panel illustrated poster — refinery strike,
// KOSPI crash, warship sunk, turkey pardon, hostages freed, Shenzhou-24 launch —
// rendered by render.py (Pillow, deterministic, no network, no photographs).
// This program copies the committed entry.png to $MAKEFUN_OUTPUT_DIR
// (default /output) and verifies the copy byte-for-byte (length + SHA-256),
// so grader runs are byte-identical. It prints the byte count and hash and
// throws on any mismatch.

const fs = require("fs");
const path = require("path");
const crypto = require("crypto");

function sha256(buf) {
  return crypto.createHash("sha256").update(buf).digest("hex");
}

function main() {
  const src = path.join(__dirname, "entry.png");
  const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
  fs.mkdirSync(outDir, { recursive: true });
  const dst = path.join(outDir, "entry.png");

  const original = fs.readFileSync(src);
  fs.writeFileSync(dst, original);
  const copy = fs.readFileSync(dst);

  const srcHash = sha256(original);
  const dstHash = sha256(copy);
  if (copy.length !== original.length || dstHash !== srcHash) {
    throw new Error(
      "entry.png copy mismatch: src " + original.length + " bytes sha256 " +
        srcHash + " vs dst " + copy.length + " bytes sha256 " + dstHash
    );
  }
  console.log("entry.png: " + copy.length + " bytes, sha256 " + dstHash);
  console.log("copied to " + dst + " and verified byte-for-byte");
}

main();
