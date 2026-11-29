// news-image-20261128: copy the front-page image for 28 November 2026
// into the grader's output directory as entry.png.
//
// The image itself is drawn by draw.py (PIL) and shipped in this repo;
// this program only places a byte-identical copy at $MAKEFUN_OUTPUT_DIR
// (default /output) so both graded runs write the same bytes.
import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
if (!existsSync(source)) {
  throw new Error(`missing entry image: ${source}`);
}
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, "entry.png"));
