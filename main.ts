// news-image-20261204 entrypoint (Node 22, standard library only).
// Copies entry.png beside this file to /output/entry.png (or
// $MAKEFUN_OUTPUT_DIR when set), after checking it against the gate limits:
// a whole PNG or JPEG, at most 1 MiB and at most 1024 by 1024 pixels.
// The copy is read back and compared byte for byte, so a run that prints
// OK wrote exactly the repository's image.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;

const here = new URL(".", import.meta.url).pathname;
const src = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const dst = join(outDir, "entry.png");

const buf = readFileSync(src);
const bytes = statSync(src).size;
if (bytes !== buf.length) throw new Error(`entry.png changed while reading`);
if (bytes > MAX_BYTES) {
  throw new Error(`entry.png is ${bytes} bytes, over the ${MAX_BYTES} cap`);
}

const dims = pictureSize(buf);
if (dims === null) throw new Error("entry.png is neither a PNG nor a JPEG");
if (dims.width > MAX_SIDE || dims.height > MAX_SIDE) {
  throw new Error(
    `entry.png is ${dims.width}x${dims.height}, over the ${MAX_SIDE}x${MAX_SIDE} cap`,
  );
}

copyFileSync(src, dst);
const back = readFileSync(dst);
if (!back.equals(buf)) throw new Error("copy back differs from entry.png");
console.log(`OK: entry.png (${bytes} bytes, ${dims.width}x${dims.height}) -> ${dst}`);

/** Width and height from a PNG IHDR or a JPEG frame header, else null. */
function pictureSize(b: Buffer): { width: number; height: number } | null {
  const u16 = (at: number): number => (b[at]! << 8) | b[at + 1]!;
  const u32 = (at: number): number =>
    ((b[at]! << 24) | (b[at + 1]! << 16) | (b[at + 2]! << 8) | b[at + 3]!) >>> 0;
  const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (
    b.length >= 24 &&
    pngMagic.every((v, i) => b[i] === v) &&
    b.subarray(12, 16).toString("ascii") === "IHDR"
  ) {
    return { width: u32(16), height: u32(20) };
  }
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8 || b[2] !== 0xff) {
    return null;
  }
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const m = b[at + 1]!;
    if (m === 0xff) at += 1;
    else if (m === 0x01 || (m >= 0xd0 && m <= 0xd8)) at += 2;
    else if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc) {
      return { width: u16(at + 7), height: u16(at + 5) };
    } else if (m === 0xd9 || m === 0xda) return null;
    else at += 2 + u16(at + 2);
  }
  return null;
}
