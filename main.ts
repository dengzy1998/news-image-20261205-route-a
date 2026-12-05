import { copyFile, mkdir, readFile, stat } from 'node:fs/promises';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const source = join(dirname(fileURLToPath(import.meta.url)), 'entry.png');
const outputDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';
const destination = join(outputDir, 'entry.png');
await mkdir(outputDir, { recursive: true });
await copyFile(source, destination);
const bytes = await readFile(destination);
if (bytes.length < 24 || !bytes.subarray(0, 8).equals(Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]))) {
  console.error('Invalid output: entry.png is not a valid PNG file.');
  process.exit(1);
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
const size = (await stat(destination)).size;
if (width > 1024 || height > 1024) {
  console.error(`Invalid output dimensions: ${width}x${height}; maximum is 1024x1024.`);
  process.exit(1);
}
if (size > 1048576) {
  console.error(`Invalid output size: ${size} bytes; maximum is 1048576 bytes.`);
  process.exit(1);
}
console.log(`Wrote ${destination}: ${width}x${height}, ${size} bytes.`);
