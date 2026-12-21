"use strict";
// Exact finite checks of conditional-context range counting.
// No claim about compact resolution proofs or asymptotic coverage.
const rng = initial => {
  let seed = initial;
  return n => {
    seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
    return Math.floor(seed / 4294967296 * n);
  };
};
const gcd = (a, b) => b ? gcd(b, a % b) : a;
const lcm = (a, b) => a / gcd(a, b) * b;
const bits = (word, S) => S.reduce((v, i, j) => v | (((word >> i) & 1) << j), 0);
function runSystems(initial, planted) {
  const rand = rng(initial);
  let nonempty = 0;
  for (let t = 0; t < 1500; t++) {
    const n = 2 + rand(7), D = 4;
    const plant = planted ? rand(1 << n) : -1;
    const load = Array(n).fill(0), es = [];
    for (let j = 0; j < 15; j++) {
      const A = [], T = [];
      for (let i = 0; i < n; i++) {
        const r = rand(4);
        if (r === 0) A.push(i);
        else if (r === 1) T.push(i);
      }
      if (!T.length) continue;
      const w = rand(1 + Math.min(...T.map(i => D - load[i])));
      if (!w) continue;
      const M = 1 + rand(1 << T.length), R = [];
      for (let a = 0; a < (1 << A.length); a++) {
        const arr = Array.from({length: 1 << T.length}, (_, j) => j);
        const hit = planted && a === bits(plant, A);
        if (hit) {
          const y = bits(plant, T);
          arr.splice(y, 1);
          arr.unshift(y);
        }
        for (let p = arr.length - 1; p > (hit ? 1 : 0); p--) {
          const q = hit ? 1 + rand(p) : rand(p + 1);
          [arr[p], arr[q]] = [arr[q], arr[p]];
        }
        R.push(new Set(arr.slice(0, planted ? M : rand(M + 1))));
      }
      for (const i of T) load[i] += w;
      es.push({A, T, w, M, R});
    }
    let c = 0;
    for (let h = 0; h < (1 << n); h++) {
      if (es.every(e => e.R[bits(h, e.A)].has(bits(h, e.T)))) c++;
    }
    if (c) nonempty++;
    if (planted && !c) throw Error("planted table incompatible");
    const L = es.reduce((v, e) => lcm(v, D * (1 + e.A.length)), 1);
    let lhs = BigInt(c) ** BigInt(L), rhs = BigInt(1 << n) ** BigInt(L);
    for (const e of es) {
      const power = BigInt(L * e.w / (D * (1 + e.A.length)));
      lhs *= BigInt(1 << e.T.length) ** power;
      rhs *= BigInt(e.M) ** power;
    }
    if (lhs > rhs) throw Error("conditional entropy probability bound violated");
  }
  return nonempty;
}
const nonemptySparse = runSystems(421923, false);
const nonemptyPlanted = runSystems(780241, true);
const rand = rng(2192323);
let miter = 0;
for (let t = 0; t < 500; t++) {
  const a = rand(3), k = 1 + rand(3), z = 1 + rand(2), M = 1 + rand(1 << k);
  const F = Array.from({length: 1 << a}, () =>
    Array.from({length: 1 << k}, () =>
      Array.from({length: 1 << z}, () => rand(2))));
  const degree = Math.max(...F.map(row => row.filter(ys => ys.some(Boolean)).length));
  let path = false;
  for (const row of F) {
    let reach = new Set([0]);
    for (let y = 0; y < row.length; y++) {
      const next = new Set(reach);
      if (row[y].some(Boolean)) for (const c of reach) next.add(c + 1);
      reach = next;
    }
    if (reach.has(M + 1)) path = true;
  }
  if (path !== (degree > M)) throw Error("degree miter semantic mismatch");
  for (const row of F) for (const ys of row) {
    if (ys.every(x => !x) === ys.some(Boolean)) throw Error("membership semantic mismatch");
  }
  miter++;
}
let sharp = 0;
for (let q = 1; q <= 7; q++) {
  const n = q + 1;
  let compatible = 0;
  for (let h = 0; h < 1 << n; h++) {
    let parity = 0;
    for (let i = 0; i < n; i++) parity ^= (h >> i) & 1;
    if (!parity) compatible++;
  }
  if (compatible !== 1 << q) throw Error("parity control");
  sharp++;
}
console.log(JSON.stringify({
  conditional_systems: 3000,
  sparse_nonempty: nonemptySparse,
  planted_nonempty: nonemptyPlanted,
  semantic_miter_systems: miter,
  sharp_parity_groups: sharp
}, null, 2));
