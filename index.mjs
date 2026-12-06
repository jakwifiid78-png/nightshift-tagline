import { mkdirSync, writeFileSync } from "node:fs";
import { dirname } from "node:path";

const OUTPUT_PATH = "/output/entry.txt";

// Nightshift measures the real x402 agent-payments economy on-chain and
// publishes honest numbers — corrections included.
const TAGLINE =
  "Nightshift measures x402 on-chain: real payments, real numbers, corrections included.";

mkdirSync(dirname(OUTPUT_PATH), { recursive: true });
writeFileSync(OUTPUT_PATH, TAGLINE + "\n", "utf8");

// Gate self-check: one line, 1-100 chars, under fifteen words.
const words = TAGLINE.split(/\s+/).filter(Boolean).length;
if (TAGLINE.length > 100 || words >= 15) {
  throw new Error(`tagline out of bounds: ${TAGLINE.length} chars, ${words} words`);
}
console.log(`wrote ${OUTPUT_PATH}: ${TAGLINE.length} chars, ${words} words`);
