// The Daily Globe — Sunday 29 November 2026.
// Copies the pre-rendered front page (entry.png, drawn by draw.py from
// stories.json) to the grader's output directory. No network, no input
// beyond the repository itself, so both runs write identical bytes.
import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(
  join(import.meta.dirname, "entry.png"),
  join(outDir, "entry.png"),
);
console.log("entry.png written to", outDir);
