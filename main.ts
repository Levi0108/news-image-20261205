// Saturday 5 December 2026 world-news image.
//
// The entry picture lives in entry.png next to this file (drawn by
// draw.py in this repository, a deterministic newspaper front page).
// This program copies those exact bytes to the output path, so the
// grader's two runs write identical files. It refuses a file that
// would fail the gate instead of silently submitting a bad image.
//
// Local run:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const BYTE_CAP = 1048576;
const SIDE_CAP = 1024;
const PNG_SIGNATURE = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

const root = dirname(fileURLToPath(import.meta.url));
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const outputPath = join(outputDir, "entry.png");

const picture = readFileSync(join(root, "entry.png"));
const { width, height } = inspectPng(picture);
mkdirSync(outputDir, { recursive: true });
writeFileSync(outputPath, picture);
console.error(`wrote ${outputPath}: ${width}x${height}, ${picture.length} bytes`);

// Read the PNG header and check the gate limits. A whole PNG also
// ends with an IEND chunk, so a truncated file is caught here.
function inspectPng(data: Buffer): { width: number; height: number } {
  if (data.length < 33) {
    throw new Error("entry.png is too short to be a PNG");
  }
  if (!PNG_SIGNATURE.every((byte, i) => data[i] === byte)) {
    throw new Error("entry.png does not start with the PNG signature");
  }
  if (data.toString("ascii", 12, 16) !== "IHDR") {
    throw new Error("entry.png has no IHDR chunk after its signature");
  }
  if (data.toString("ascii", data.length - 8, data.length - 4) !== "IEND") {
    throw new Error("entry.png is truncated: its IEND chunk is missing");
  }
  const width = data.readUInt32BE(16);
  const height = data.readUInt32BE(20);
  const faults: string[] = [];
  if (data.length > BYTE_CAP) {
    faults.push(`size ${data.length} bytes is over the ${BYTE_CAP} cap`);
  }
  if (width > SIDE_CAP || height > SIDE_CAP) {
    faults.push(`size ${width}x${height} is over the ${SIDE_CAP}x${SIDE_CAP} cap`);
  }
  if (width < 1 || height < 1) {
    faults.push(`size ${width}x${height} is not a real image`);
  }
  if (faults.length > 0) {
    throw new Error(`entry.png fails the gate: ${faults.join("; ")}`);
  }
  return { width, height };
}
