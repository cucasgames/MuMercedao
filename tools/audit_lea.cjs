// Batch implementation of tools/mu_crypto.py decrypt_lea256 for the offline scanner.
const fs = require('node:fs');
const data = fs.readFileSync(0);
if (data.length < 768 || data.length % 16) throw Error('Incomplete batch');
const a = new Uint32Array(data.buffer, data.byteOffset, data.length / 4);
for (let i = 192; i < a.length; i += 4) {
    let x = a[i], y = a[i+1], z = a[i+2], w = a[i+3];
    for (let k = 186; k >= 0; k -= 6) {
        const j = ((x >>> 9 | x << 23) - (w ^ a[k])) ^ a[k+1];
        const l = ((y << 5 | y >>> 27) - (j ^ a[k+2])) ^ a[k+3];
        const m = ((z << 3 | z >>> 29) - (l ^ a[k+4])) ^ a[k+5];
        x = w; y = j; z = l; w = m;
    }
    a[i] = x; a[i+1] = y; a[i+2] = z; a[i+3] = w;
}
process.stdout.write(data.subarray(768));
