/* Daily-paper question generators (built into data/gen.js by tools/gen/build_gen.py, which inserts the z-table).
   Every generator takes a seeded random function r() and returns a fresh MCQ with new numbers:
   { q, o: [options], a: index of the correct option, e: worked explanation, t: topic }.
   Wrong options are typical mistakes (no continuity correction, σ instead of σ/√n, wrong units, ...).
   Course conventions: z rounded to 2 d.p., table values Φ to 4 d.p., reverse look-up = first z whose Φ reaches the area,
   geometric / negative binomial = number of FAILURES before the 1st / r-th success, AP = lecture method. */
(function () {
  "use strict";
  const PHI = __PHI__;                                    // Φ(0.00) … Φ(3.99), 4 d.p. (same values as the paper table)
  const r2 = (x) => Math.round((x + (x >= 0 ? 1e-9 : -1e-9)) * 100) / 100;
  const r4 = (x) => Math.round((x + 1e-12) * 1e4) / 1e4;
  function phi(z) { z = r2(z); const i = Math.round(Math.abs(z) * 100); const v = i >= PHI.length ? 1 : PHI[i]; return z < 0 ? r4(1 - v) : v; }
  function zfor(p) { for (let k = -399; k <= 399; k++) { const z = k / 100; if (phi(z) >= p - 1e-12) return z; } return 3.99; }
  const f4 = (x) => (Math.abs(x) < 5e-5 ? 0 : x).toFixed(4);
  const f2 = (x) => (Math.abs(x) < 5e-3 ? 0 : x).toFixed(2);
  const zs = (z) => (z < 0 ? "−" : "") + Math.abs(z).toFixed(2);
  const num = (x, d = 4) => { const s = (+x).toFixed(d).replace(/\.?0+$/, ""); return s.replace(/^-/, "−"); };
  const ri = (r, a, b) => a + Math.floor(r() * (b - a + 1));
  const pick = (r, a) => a[Math.floor(r() * a.length)];
  const fact = (n) => { let f = 1; for (let i = 2; i <= n; i++) f *= i; return f; };
  const C = (n, k) => (k < 0 || k > n) ? 0 : fact(n) / (fact(k) * fact(n - k));
  const gcd = (a, b) => (b ? gcd(b, a % b) : Math.abs(a));
  const frac = (n, d) => { const g = gcd(n, d); n /= g; d /= g; return d === 1 ? String(n) : `${n}/${d}`; };
  const P = (z) => `Φ(${zs(z)})`;

  function mk(r, q, ans, wrongs, e, t) {                 // build a 4-option MCQ with distinct options
    const o = [String(ans)];
    for (const w of wrongs) { const s = String(w); if (!o.includes(s) && o.length < 4) o.push(s); }
    const n0 = parseFloat(String(ans).replace("−", "-").replace(/^[a-z ]+/i, ""));
    for (let k = 1; o.length < 4 && k < 12; k++) {             // pad with near-miss values if two mistakes gave the same number
      const dec = (String(ans).split(".")[1] || "").replace(/\D.*$/, "").length, step = dec === 0 ? Math.max(1, Math.round(Math.abs(n0) * 0.06)) : Math.max(Math.abs(n0) * 0.06, 13 * 10 ** -dec);
      const s = isNaN(n0) ? `${ans} – not always` : (n0 + step * Math.ceil(k / 2) * (k % 2 ? 1 : -1)).toFixed(dec);
      if (!o.includes(s)) o.push(s);
    }
    const ord = o.map((_, i) => i); for (let i = ord.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [ord[i], ord[j]] = [ord[j], ord[i]]; }
    return { q, o: ord.map((i) => o[i]), a: ord.indexOf(0), e, t };
  }

  // ======================= DA1013 · Continuous distributions =======================
  const CTX = [["Exam marks", ""], ["Box weights", " g"], ["Waiting times", " min"], ["Heights", " cm"], ["Battery lives", " h"], ["Delivery times", " min"]];
  const MS = [[60, 10], [62, 12], [70, 8], [100, 15], [120, 10], [250, 50], [500, 10], [40, 6], [165, 7], [14, 1.5]];
  function nset(r) { const [mu, sd] = pick(r, MS), [ctx, u] = pick(r, CTX); return { mu, sd, ctx, u }; }
  const xAt = (r, mu, sd, lo, hi) => { const z = ri(r, lo, hi) / 100; const x = mu + z * sd; return sd < 3 ? Math.round(x * 10) / 10 : Math.round(x); };
  const D13 = [
    function normLT(r) {
      const { mu, sd, ctx, u } = nset(r); const x = xAt(r, mu, sd, -230, 230), z = r2((x - mu) / sd), p = phi(z);
      return mk(r, `${ctx} ~ N(${mu}, ${sd}²)${u}. Find P(X &lt; ${num(x)}).`, f4(p), [f4(1 - p), f4(phi(r2((x - mu) / (sd * sd)))), f4(phi(-z))],
        `z = (${num(x)} − ${mu})/${sd} = ${zs(z)} (2 d.p.). P(X &lt; ${num(x)}) = ${P(z)} = ${f4(p)}${z < 0 ? ` (= 1 − ${P(-z)})` : ""}.`, "Normal · left area");
    },
    function normGT(r) {
      const { mu, sd, ctx, u } = nset(r); const x = xAt(r, mu, sd, -200, 230), z = r2((x - mu) / sd), p = 1 - phi(z);
      return mk(r, `${ctx} ~ N(${mu}, ${sd}²)${u}. Find P(X &gt; ${num(x)}).`, f4(p), [f4(1 - p), f4(1 - phi(r2((x - mu) / (sd * sd)))), f4(phi(z) - 0.5)],
        `z = (${num(x)} − ${mu})/${sd} = ${zs(z)}. Right area = 1 − ${P(z)} = 1 − ${f4(phi(z))} = ${f4(p)}.`, "Normal · right area");
    },
    function normBTW(r) {
      const { mu, sd, ctx, u } = nset(r); let a = xAt(r, mu, sd, -220, 40), b = xAt(r, mu, sd, 20, 220); if (b <= a) b = a + sd;
      const za = r2((a - mu) / sd), zb = r2((b - mu) / sd), p = phi(zb) - phi(za);
      return mk(r, `${ctx} ~ N(${mu}, ${sd}²)${u}. Find P(${num(a)} &lt; X &lt; ${num(b)}).`, f4(p), [f4(phi(zb) + phi(za) - 1 + (za < 0 ? 0.0001 : 0)), f4(1 - p), f4(phi(zb))],
        `z₁ = ${zs(za)}, z₂ = ${zs(zb)}. P = ${P(zb)} − ${P(za)} = ${f4(phi(zb))} − ${f4(phi(za))} = ${f4(p)}.`, "Normal · between");
    },
    function inverse(r) {
      const { mu, sd, ctx, u } = nset(r); const top = pick(r, [1, 2.5, 5, 10, 15, 20]); const left = r4(1 - top / 100), z = zfor(left), x = mu + z * sd;
      return mk(r, `${ctx} ~ N(${mu}, ${sd}²)${u}. Find the value that only the top ${top}% exceed.`, f2(x), [f2(mu - z * sd), f2(mu + r2(z + 0.3) * sd), f2(mu + z)],
        `Left area = 1 − ${top / 100} = ${left}. First z with Φ(z) ≥ ${left}: z = ${zs(z)} (${P(z)} = ${f4(phi(z))}). x = μ + zσ = ${mu} + ${zs(z)} × ${sd} = ${f2(x)}.`, "Normal · backwards (find x)");
    },
    function empirical(r) {
      const { mu, sd, ctx, u } = nset(r); const k = pick(r, [1, 2, 3]); const mode = pick(r, ["in", "below", "above"]);
      const inside = { 1: 68, 2: 95, 3: 99.7 }[k], tail = (100 - inside) / 2;
      const q = mode === "in" ? `between ${num(mu - k * sd)} and ${num(mu + k * sd)}` : mode === "below" ? `below ${num(mu - k * sd)}` : `above ${num(mu + k * sd)}`;
      const ans = mode === "in" ? inside : tail;
      return mk(r, `${ctx} ~ N(${mu}, ${sd}²)${u}. Using the empirical rule, what percentage lie ${q}?`, `${num(ans)}%`, [`${num(mode === "in" ? tail : inside)}%`, `${num(inside / 2)}%`, `${num(mode === "in" ? { 1: 95, 2: 99.7, 3: 68 }[k] : 100 - tail)}%`],
        `${num(mu - k * sd)} and ${num(mu + k * sd)} are μ ± ${k}σ, which holds ${inside}%. ${mode === "in" ? "" : `Each tail outside holds (100 − ${inside})/2 = ${num(tail)}%.`}`, "Normal · empirical rule");
    },
    function zcompare(r) {
      const a = pick(r, MS), b = pick(r, MS); const xa = a[0] + ri(r, 5, 20) / 10 * a[1], xb = b[0] + ri(r, 5, 20) / 10 * b[1];
      const za = (xa - a[0]) / a[1], zb = (xb - b[0]) / b[1]; if (Math.abs(za - zb) < 0.05) return D13[0](r);
      return mk(r, `Nimal scored ${num(xa, 1)} in a test ~ N(${a[0]}, ${a[1]}²); Kasun scored ${num(xb, 1)} in a test ~ N(${b[0]}, ${b[1]}²). Who did relatively better?`,
        za > zb ? "Nimal" : "Kasun", [za > zb ? "Kasun" : "Nimal", "They did equally well", xa > xb ? "Kasun, because of the smaller mark" : "Nimal, because of the smaller mark"],
        `z(Nimal) = (${num(xa, 1)} − ${a[0]})/${a[1]} = ${f2(za)}; z(Kasun) = (${num(xb, 1)} − ${b[0]})/${b[1]} = ${f2(zb)}. The larger z is relatively better.`, "Normal · z-score comparison");
    },
    function uniProb(r) {
      const a = ri(r, 0, 30), b = a + pick(r, [4, 5, 8, 10, 12, 16, 20]); let c = a + ri(r, 0, b - a - 2), d = c + ri(r, 1, b - c);
      const p = (d - c) / (b - a);
      return mk(r, `X ~ U(${a}, ${b}). Find P(${c} &lt; X &lt; ${d}).`, f4(p), [f4((d - c) / b), f4(1 - p), f4((d - c) / (b - a + 1))],
        `Flat pdf of height 1/(${b} − ${a}). Probability = width × height = (${d} − ${c})/(${b} − ${a}) = ${f4(p)}.`, "Uniform · probability");
    },
    function uniMV(r) {
      const a = ri(r, 0, 40), b = a + pick(r, [2, 4, 6, 8, 10, 12, 20]); const m = (a + b) / 2, v = (b - a) ** 2 / 12;
      return mk(r, `X ~ U(${a}, ${b}). Find the mean and variance.`, `mean ${num(m)}, variance ${f4(v)}`,
        [`mean ${num(m)}, variance ${f4((b - a) / 12)}`, `mean ${num((b - a) / 2)}, variance ${f4(v)}`, `mean ${num(m)}, variance ${f4((b - a) ** 2 / 4)}`],
        `Mean = (a + b)/2 = ${num(m)}. Variance = (b − a)²/12 = ${b - a}²/12 = ${f4(v)}.`, "Uniform · mean and variance");
    },
    function findK(r) {
      const m = pick(r, [1, 2, 3]), c = pick(r, [1, 2, 3, 4]); const n = m + 1, d = c ** (m + 1);
      const fx = m === 1 ? "kx" : `kx${m === 2 ? "²" : "³"}`;
      return mk(r, `f(x) = ${fx} for 0 &lt; x &lt; ${c} (0 otherwise) is a pdf. Find k.`, frac(n, d), [frac(1, d), frac(m + 1, c ** m), frac(n, d * 2)],
        `Total area = 1: ∫₀^${c} ${fx} dx = k·${c}^${m + 1}/${m + 1} = 1, so k = ${m + 1}/${d} = ${frac(n, d)}.`, "pdf · find k");
    },
    function meanPdf(r) {
      const m = pick(r, [1, 2, 3]), c = pick(r, [1, 2, 3, 4, 6]); const E = (m + 1) * c / (m + 2);
      const k = frac(m + 1, c ** (m + 1)); const fx = m === 1 ? "x" : `x${m === 2 ? "²" : "³"}`;
      return mk(r, `f(x) = (${k})${fx}, 0 &lt; x &lt; ${c}. Find E(X).`, f4(E), [f4(c / 2), f4(m * c / (m + 1)), f4((m + 1) * c * c / (m + 3))],
        `E(X) = ∫ x f(x) dx = (${k})·${c}^${m + 2}/${m + 2} = ${m + 1}·${c}/${m + 2} = ${f4(E)}.`, "pdf · expected value");
    },
    function expoGT(r) {
      const lam = pick(r, [0.5, 1, 2, 3, 4]), t = pick(r, [15, 20, 30, 40, 45, 50, 90]); const p = Math.exp(-lam * t / 60);
      return mk(r, `Customers arrive as a Poisson process at λ = ${lam} per minute. Find P(the first customer takes MORE than ${t} seconds).`, f4(p),
        [f4(1 - p), f4(Math.exp(-lam * t)), f4(lam * Math.exp(-lam * t / 60))],
        `Same units: ${t} s = ${num(t / 60)} min. P(T &gt; t) = e^(−λt) = e^(−${num(lam * t / 60)}) = ${f4(p)}.`, "Exponential · survival");
    },
    function expoMean(r) {
      const m = pick(r, [4, 5, 8, 10, 12, 15, 20]), t = pick(r, [2, 3, 5, 6, 8, 10]); const p = 1 - Math.exp(-t / m);
      return mk(r, `Lifetimes ~ Exponential with mean ${m} years. Find P(a lifetime is less than ${t} years).`, f4(p), [f4(1 - p), f4(1 - Math.exp(-t * m)), f4(t / m)],
        `λ = 1/mean = 1/${m}. P(T &lt; ${t}) = 1 − e^(−${t}/${m}) = ${f4(p)}.`, "Exponential · CDF");
    },
    function memoryless(r) {
      const m = pick(r, [10, 12, 15, 20, 30]), w = pick(r, [5, 10, 15, 20]), s = pick(r, [5, 6, 10, 12]); const p = Math.exp(-s / m);
      return mk(r, `Waiting time ~ Exponential, mean ${m} min. You have already waited ${w} min. Find P(you wait more than ${s} MORE minutes).`, f4(p),
        [f4(Math.exp(-(w + s) / m)), f4(Math.exp(-w / m)), f4(1 - p)],
        `Memoryless: the ${w} min already waited do not matter. P(T &gt; ${s}) = e^(−${s}/${m}) = ${f4(p)}.`, "Exponential · memoryless");
    },
    function gamma2(r) {
      const m = pick(r, [5, 8, 10, 12, 15]), x = pick(r, [10, 12, 15, 20, 25, 30]); const lx = x / m, p = 1 - Math.exp(-lx) * (1 + lx);
      return mk(r, `Times between arrivals are exponential with mean ${m} min. Find P(the total time until TWO arrivals is less than ${x} min).`, f4(p),
        [f4(1 - Math.exp(-lx)), f4(Math.exp(-lx) * (1 + lx)), f4(1 - Math.exp(-2 * lx))],
        `Gamma(2, λ = 1/${m}). λx = ${f4(lx)}. P(X ≤ x) = 1 − e^(−λx)(1 + λx) = 1 − ${f4(Math.exp(-lx))} × ${f4(1 + lx)} = ${f4(p)}.`, "Gamma · time to 2nd event");
    },
    function clt(r) {
      const mu = pick(r, [40, 50, 60, 100, 200]), sd = pick(r, [6, 8, 10, 12, 15, 20]), n = pick(r, [25, 36, 49, 64, 100]); const se = sd / Math.sqrt(n);
      const a = Math.round((mu + ri(r, -200, 200) / 100 * se) * 10) / 10, z = r2((a - mu) / se), p = phi(z);
      return mk(r, `A population has mean ${mu} and SD ${sd}. A random sample of n = ${n} is taken. Find P(X̄ &lt; ${num(a)}).`, f4(p),
        [f4(phi(r2((a - mu) / sd))), f4(1 - p), f4(phi(r2((a - mu) / (sd / n))))],
        `CLT: X̄ ≈ N(${mu}, ${sd}²/${n}). SE = ${sd}/√${n} = ${num(se)}. z = (${num(a)} − ${mu})/${num(se)} = ${zs(z)}. P = ${P(z)} = ${f4(p)}.`, "Sample mean · CLT");
    },
    function within(r) {
      const sd = pick(r, [2, 3, 3.5, 4, 5, 6]), n = pick(r, [16, 25, 36, 49, 64]), se = sd / Math.sqrt(n); const d = r2(se * pick(r, [1, 1.5, 2, 2.5, 3]));
      const z = r2(d / se), p = 2 * phi(z) - 1;
      return mk(r, `σ = ${sd}, n = ${n}. Find the probability that the sample mean lies within ±${num(d)} of the true mean μ.`, f4(p),
        [f4(phi(z)), f4(2 * phi(r2(d / sd)) - 1), f4(1 - p)],
        `SE = ${sd}/√${n} = ${num(se)}. z = ${num(d)}/${num(se)} = ${zs(z)}. P = 2Φ(z) − 1 = 2 × ${f4(phi(z))} − 1 = ${f4(p)}.`, "Sample mean · within ± d");
    },
    function ssize(r) {
      const sd = pick(r, [2, 3, 4, 5, 6, 8, 10, 12]), k = pick(r, [4, 5, 8, 10, 20, 40]); const se = sd / k;
      return mk(r, `The population SD is ${sd}. How large a sample makes the standard error of the mean equal to ${num(se)}?`, String(k * k), [String(k), String(2 * k), num(sd * sd / se)],
        `SE = σ/√n ⇒ √n = σ/SE = ${sd}/${num(se)} = ${k} ⇒ n = ${k * k}.`, "Sample size");
    },
    function sumN(r) {
      const m1 = pick(r, [10, 15, 20, 25]), s1 = pick(r, [2, 3, 4]), m2 = pick(r, [8, 10, 12, 15]), s2 = pick(r, [1, 2, 3]);
      const sd = Math.sqrt(s1 * s1 + s2 * s2), t = Math.round(m1 + m2 + ri(r, 30, 200) / 100 * sd), z = r2((t - m1 - m2) / sd), p = 1 - phi(z);
      const zw = r2((t - m1 - m2) / (s1 + s2));
      return mk(r, `X ~ N(${m1}, ${s1}²) and Y ~ N(${m2}, ${s2}²) are independent. Find P(X + Y &gt; ${t}).`, f4(p), [f4(1 - phi(zw)), f4(phi(z)), f4(1 - phi(r2((t - m1 - m2) / (s1 * s1 + s2 * s2))))],
        `X + Y ~ N(${m1 + m2}, ${s1 * s1} + ${s2 * s2} = ${s1 * s1 + s2 * s2}) – variances add. σ = ${f4(sd)}. z = (${t} − ${m1 + m2})/${f4(sd)} = ${zs(z)}. P = 1 − ${P(z)} = ${f4(p)}.`, "Sum of normals");
    },
    function diffN(r) {
      const m1 = pick(r, [18, 20, 22, 25]), s1 = pick(r, [2, 3, 4]), m2 = pick(r, [12, 15, 18, 20]), s2 = pick(r, [1, 2, 3]);
      const v = s1 * s1 + s2 * s2, sd = Math.sqrt(v), z = r2((0 - (m1 - m2)) / sd), p = 1 - phi(z);
      const wrongSd = Math.sqrt(Math.abs(s1 * s1 - s2 * s2)) || 1;
      return mk(r, `X ~ N(${m1}, ${s1}²) and Y ~ N(${m2}, ${s2}²) are independent. Find P(X &gt; Y).`, f4(p), [f4(1 - phi(r2(-(m1 - m2) / wrongSd))), f4(1 - p), f4(phi(r2((m1 - m2) / (s1 + s2))))],
        `D = X − Y ~ N(${m1 - m2}, ${s1 * s1} + ${s2 * s2} = ${v}) – variances ADD even for a difference. z = (0 − ${m1 - m2})/${f4(sd)} = ${zs(z)}. P(D &gt; 0) = 1 − ${P(z)} = ${f4(p)}.`, "Difference of normals");
    },
    function binApprox(r) {
      const n = pick(r, [50, 60, 80, 100, 120, 150, 200]), p = pick(r, [0.2, 0.25, 0.3, 0.4, 0.5]); const mu = n * p, sd = Math.sqrt(n * p * (1 - p));
      const k = Math.round(mu + ri(r, -150, 150) / 100 * sd), kind = pick(r, ["lt", "le", "gt", "ge"]);
      const cc = { lt: k - 0.5, le: k + 0.5, gt: k + 0.5, ge: k - 0.5 }[kind], up = kind === "gt" || kind === "ge";
      const val = (x) => { const z = r2((x - mu) / sd); return up ? 1 - phi(z) : phi(z); };
      const sym = { lt: "&lt;", le: "≤", gt: "&gt;", ge: "≥" }[kind];
      return mk(r, `X ~ Bin(${n}, ${p}). Use the normal approximation to find P(X ${sym} ${k}).`, f4(val(cc)), [f4(val(k)), f4(val(up ? cc - 1 : cc + 1)), f4(val(cc) * 0.5 + (up ? 0 : 0.5))],
        `μ = np = ${num(mu)}, σ = √(np(1 − p)) = ${f4(sd)}. Continuity correction: X ${sym} ${k} → Y ${up ? "&gt;" : "&lt;"} ${cc}. z = (${cc} − ${num(mu)})/${f4(sd)} = ${zs(r2((cc - mu) / sd))}. P = ${f4(val(cc))}.`, "Normal approx. to Binomial");
    },
    function poisApprox(r) {
      const lam = pick(r, [25, 36, 49, 64, 81, 100]), sd = Math.sqrt(lam); const k = Math.round(lam + ri(r, 30, 200) / 100 * sd);
      const z = r2((k - 0.5 - lam) / sd), p = 1 - phi(z);
      return mk(r, `X ~ Po(${lam}). Use the normal approximation to find P(X ≥ ${k}).`, f4(p), [f4(1 - phi(r2((k - lam) / sd))), f4(1 - phi(r2((k + 0.5 - lam) / sd))), f4(1 - phi(r2((k - 0.5 - lam) / lam)))],
        `Y ~ N(${lam}, ${lam}), σ = ${sd}. X ≥ ${k} → Y &gt; ${k - 0.5}. z = (${k - 0.5} − ${lam})/${sd} = ${zs(z)}. P = 1 − ${P(z)} = ${f4(p)}.`, "Normal approx. to Poisson");
    },
    function beta(r) {
      const a = ri(r, 1, 6), b = ri(r, 1, 6); const v = a * b / ((a + b) ** 2 * (a + b + 1));
      return pick(r, [0, 1]) ? mk(r, `X ~ Beta(${a}, ${b}). Find E(X).`, frac(a, a + b), [frac(b, a + b), frac(a, a + b + 1), a === b ? "1" : frac(a, b)],
        `E(X) = α/(α + β) = ${a}/${a + b} = ${frac(a, a + b)}.`, "Beta · mean")
        : mk(r, `X ~ Beta(${a}, ${b}). Find Var(X).`, f4(v), [f4(a * b / ((a + b) ** 2)), f4(a / (a + b) ** 2), f4(a * b / ((a + b) * (a + b + 1)))],
        `Var = αβ/[(α + β)²(α + β + 1)] = ${a * b}/(${(a + b) ** 2} × ${a + b + 1}) = ${f4(v)}.`, "Beta · variance");
    },
    function tfchi(r) {
      const kind = pick(r, ["t", "F", "chi", "gam"]);
      if (kind === "t") { const nu = ri(r, 3, 30); return mk(r, `T ~ t with ${nu} degrees of freedom. Find Var(T).`, f4(nu / (nu - 2)), [f4(nu / (nu - 1)), "1.0000", f4((nu - 2) / nu)], `Var = ν/(ν − 2) = ${nu}/${nu - 2} = ${f4(nu / (nu - 2))}. (E(T) = 0.)`, "t distribution"); }
      if (kind === "F") { const n1 = ri(r, 2, 12), n2 = ri(r, 3, 30); return mk(r, `F ~ F(${n1}, ${n2}). Find E(F).`, f4(n2 / (n2 - 2)), [f4(n1 / (n1 - 2 || 1)), f4(n2 / n1), f4(n1 / n2)], `E(F) = ν₂/(ν₂ − 2) = ${n2}/${n2 - 2} = ${f4(n2 / (n2 - 2))}. It depends only on the DENOMINATOR df.`, "F distribution"); }
      if (kind === "chi") { const nu = ri(r, 2, 30); return mk(r, `X ~ χ² with ${nu} df. Find the mean and variance.`, `mean ${nu}, variance ${2 * nu}`, [`mean ${nu}, variance ${nu}`, `mean ${nu / 2}, variance ${nu}`, `mean ${2 * nu}, variance ${4 * nu}`], `χ²(ν) = Gamma(ν/2, ½): mean = ν = ${nu}, variance = 2ν = ${2 * nu}.`, "Chi-square"); }
      const a = ri(r, 2, 6), lam = pick(r, [0.5, 1, 2, 4]); return mk(r, `X ~ Gamma(α = ${a}, λ = ${lam}). Find E(X) and Var(X).`, `E ${num(a / lam)}, Var ${num(a / lam / lam)}`, [`E ${num(a * lam)}, Var ${num(a * lam * lam)}`, `E ${num(a / lam)}, Var ${num(a / lam)}`, `E ${num(lam / a)}, Var ${num(lam / a / a)}`], `E = α/λ = ${num(a / lam)}; Var = α/λ² = ${num(a / lam / lam)}.`, "Gamma · moments");
    },
  ];

  // ======================= DA1011 · Discrete distributions =======================
  const D11 = [
    function binPMF(r) {
      const n = ri(r, 5, 12), p = pick(r, [0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6]), k = ri(r, 0, Math.min(n, 5)), q = 1 - p;
      const v = C(n, k) * p ** k * q ** (n - k);
      return mk(r, `X ~ Bin(${n}, ${p}). Find P(X = ${k}).`, f4(v), [f4(p ** k * q ** (n - k)), f4(C(n, k) * p ** (n - k) * q ** k), f4(C(n, k) * p ** k)],
        `P(X = ${k}) = ${n}C${k} p^${k} q^${n - k} = ${C(n, k)} × ${p}^${k} × ${num(q)}^${n - k} = ${f4(v)}.`, "Binomial pmf");
    },
    function binAtLeast1(r) {
      const n = ri(r, 3, 15), p = pick(r, [0.05, 0.1, 0.15, 0.2, 0.3]), q = 1 - p; const v = 1 - q ** n;
      return mk(r, `Each item is defective with probability ${p}, independently. In ${n} items, find P(at least one defective).`, f4(v), [f4(q ** n), f4(1 - p ** n), f4(n * p * q ** (n - 1))],
        `Complement: P(X ≥ 1) = 1 − P(X = 0) = 1 − ${num(q)}^${n} = ${f4(v)}.`, "Binomial · at least one");
    },
    function binMV(r) {
      const n = ri(r, 10, 60), p = pick(r, [0.1, 0.2, 0.25, 0.4, 0.5, 0.6, 0.75]); const m = n * p, v = n * p * (1 - p);
      return mk(r, `X ~ Bin(${n}, ${p}). Find the mean and variance.`, `mean ${num(m)}, variance ${num(v)}`, [`mean ${num(m)}, variance ${num(m)}`, `mean ${num(n * (1 - p))}, variance ${num(v)}`, `mean ${num(m)}, variance ${num(v * (1 - p))}`],
        `Mean = np = ${num(m)}; variance = np(1 − p) = ${num(v)}.`, "Binomial · mean and variance");
    },
    function poisPMF(r) {
      const lam = pick(r, [0.5, 1, 1.5, 2, 2.5, 3, 4, 5]), k = ri(r, 0, 5); const v = Math.exp(-lam) * lam ** k / fact(k);
      return mk(r, `X ~ Po(${lam}). Find P(X = ${k}).`, f4(v), [f4(lam ** k / fact(k) * Math.exp(-k)), f4(Math.exp(-lam) * lam ** k), f4(1 - v)],
        `P(X = ${k}) = e^(−${lam}) ${lam}^${k}/${k}! = ${f4(v)}.`, "Poisson pmf");
    },
    function poisScale(r) {
      const rate = pick(r, [3, 4, 6, 8, 12]), mins = pick(r, [10, 15, 20, 30]), k = ri(r, 0, 4); const lam = rate * mins / 60, v = Math.exp(-lam) * lam ** k / fact(k);
      return mk(r, `Calls arrive at ${rate} per hour (Poisson). Find P(exactly ${k} calls in ${mins} minutes).`, f4(v), [f4(Math.exp(-rate) * rate ** k / fact(k)), f4(Math.exp(-lam)), f4(1 - v)],
        `Scale the rate: λ = ${rate} × ${mins}/60 = ${num(lam)}. P(X = ${k}) = e^(−${num(lam)}) ${num(lam)}^${k}/${k}! = ${f4(v)}.`, "Poisson · rate scaling");
    },
    function poisSum(r) {
      const a = pick(r, [1, 1.5, 2, 2.5]), b = pick(r, [0.5, 1, 2, 3]), k = ri(r, 1, 5); const l = a + b, v = Math.exp(-l) * l ** k / fact(k);
      return mk(r, `X ~ Po(${a}) and Y ~ Po(${b}) are independent. Find P(X + Y = ${k}).`, f4(v), [f4(Math.exp(-a * b) * (a * b) ** k / fact(k)), f4(Math.exp(-a) * a ** k / fact(k)), f4(1 - v)],
        `X + Y ~ Po(${a} + ${b} = ${num(l)}). P = e^(−${num(l)}) ${num(l)}^${k}/${k}! = ${f4(v)}.`, "Sum of Poissons");
    },
    function geom(r) {
      const p = pick(r, [0.2, 0.25, 0.3, 0.4, 0.5, 0.6]), q = 1 - p, k = ri(r, 0, 5); const v = q ** k * p;
      return pick(r, [0, 1]) ? mk(r, `X = number of FAILURES before the first success, with p = ${p}. Find P(X = ${k}).`, f4(v), [f4(q ** (k - 1 < 0 ? 0 : k - 1) * p), f4(p ** k * q), f4(q ** k)],
        `Geometric (failures): P(X = k) = q^k p = ${num(q)}^${k} × ${p} = ${f4(v)}.`, "Geometric pmf")
        : mk(r, `X = number of FAILURES before the first success, with p = ${p}. Find E(X).`, f4(q / p), [f4(1 / p), f4(p / q), f4(q / (p * p))], `E(X) = q/p = ${num(q)}/${p} = ${f4(q / p)}. (1/p would count TRIALS.)`, "Geometric mean");
    },
    function negbin(r) {
      const p = pick(r, [0.3, 0.4, 0.5, 0.6]), q = 1 - p, rr = pick(r, [2, 3]), k = ri(r, 0, 5); const v = C(k + rr - 1, k) * p ** rr * q ** k;
      return mk(r, `X = number of FAILURES before the ${rr === 2 ? "2nd" : "3rd"} success, p = ${p}. Find P(X = ${k}).`, f4(v), [f4(C(k + rr, k) * p ** rr * q ** k), f4(p ** rr * q ** k), f4(C(k + rr - 1, k) * p ** k * q ** rr)],
        `Negative binomial: P(X = k) = (k + r − 1)C(k) p^r q^k = ${C(k + rr - 1, k)} × ${p}^${rr} × ${num(q)}^${k} = ${f4(v)}.`, "Negative binomial pmf");
    },
    function hyper(r) {
      const N = ri(r, 10, 20), K = ri(r, 3, Math.floor(N / 2)), n = ri(r, 3, 6), k = ri(r, 0, Math.min(K, n)); const v = C(K, k) * C(N - K, n - k) / C(N, n);
      const pb = K / N, vb = C(n, k) * pb ** k * (1 - pb) ** (n - k);
      return mk(r, `A box has ${N} items, ${K} of them defective. ${n} are chosen without replacement. Find P(exactly ${k} defective).`, f4(v), [f4(vb), f4(C(K, k) / C(N, n)), f4(C(K, k) * C(N - K, n - k) / C(N, k))],
        `Hypergeometric: [${K}C${k} × ${N - K}C${n - k}]/${N}C${n} = (${C(K, k)} × ${C(N - K, n - k)})/${C(N, n)} = ${f4(v)}.`, "Hypergeometric");
    },
    function dunif(r) {
      const n = ri(r, 4, 20); const m = (n + 1) / 2, v = (n * n - 1) / 12;
      return mk(r, `X is discrete uniform on {1, 2, …, ${n}}. Find the mean and variance.`, `mean ${num(m)}, variance ${f4(v)}`, [`mean ${num(n / 2)}, variance ${f4(v)}`, `mean ${num(m)}, variance ${f4((n - 1) ** 2 / 12)}`, `mean ${num(m)}, variance ${f4((n * n + 1) / 12)}`],
        `Mean = (n + 1)/2 = ${num(m)}; variance = (n² − 1)/12 = ${f4(v)}.`, "Discrete uniform");
    },
    function pmfTable(r) {
      let ps; do { const a = ri(r, 1, 7), b = ri(r, 1, 7), c = ri(r, 1, 7); const d = 20 - a - b - c; ps = [a, b, c, d]; } while (ps[3] < 1);
      ps = ps.map((x) => x / 20); const xs = [0, 1, 2, 3]; const E = xs.reduce((s, x, i) => s + x * ps[i], 0), E2 = xs.reduce((s, x, i) => s + x * x * ps[i], 0), V = E2 - E * E;
      const tbl = xs.map((x, i) => `P(X = ${x}) = ${num(ps[i])}`).join(", ");
      return pick(r, [0, 1]) ? mk(r, `${tbl}. Find E(X).`, f4(E), [f4(E2), f4(1.5), f4(E / 4)], `E(X) = Σ x p(x) = ${f4(E)}.`, "pmf · expected value")
        : mk(r, `${tbl}. Find Var(X).`, f4(V), [f4(E2), f4(E2 - E), f4(Math.abs(E * E - E2 / 2))], `E(X) = ${f4(E)}, E(X²) = ${f4(E2)}. Var = E(X²) − [E(X)]² = ${f4(V)}.`, "pmf · variance");
    },
    function multinom(r) {
      const n = ri(r, 4, 6); let x1 = ri(r, 0, n), x2 = ri(r, 0, n - x1), x3 = n - x1 - x2; const p1 = pick(r, [0.2, 0.3, 0.5]), p2 = pick(r, [0.2, 0.3]), p3 = r4(1 - p1 - p2);
      const coef = fact(n) / (fact(x1) * fact(x2) * fact(x3)), base = p1 ** x1 * p2 ** x2 * p3 ** x3, v = coef * base;
      return mk(r, `Each trial gives A, B or C with probabilities ${p1}, ${p2}, ${num(p3)}. In ${n} trials, find P(${x1} A, ${x2} B, ${x3} C).`, f4(v), [f4(base), f4(C(n, x1) * base), f4(v / 2)],
        `Multinomial: ${n}!/(${x1}! ${x2}! ${x3}!) × ${p1}^${x1} × ${p2}^${x2} × ${num(p3)}^${x3} = ${coef} × ${f4(base)} = ${f4(v)}.`, "Multinomial");
    },
  ];

  // ======================= DA1014 · IR evaluation and communication =======================
  function rlist(r) {
    const L = ri(r, 6, 10), rel = new Set(); const nr = ri(r, 2, 4); while (rel.size < nr) rel.add(ri(r, 1, L));
    const R = nr + ri(r, 0, 3); const marks = Array.from({ length: L }, (_, i) => rel.has(i + 1) ? "R" : "N");
    return { L, rel: [...rel].sort((a, b) => a - b), R, txt: `Ranked results 1–${L}: ${marks.join(" ")} (R = relevant). The collection has ${R} relevant documents in total.` };
  }
  const D14 = [
    function channels(r) { const n = ri(r, 4, 25); return mk(r, `A team has ${n} members. How many communication channels are there?`, String(n * (n - 1) / 2), [String(n * (n - 1)), String(n * n), String(n * (n + 1) / 2)], `Channels = n(n − 1)/2 = ${n} × ${n - 1}/2 = ${n * (n - 1) / 2}.`, "Communication channels"); },
    function precision(r) { const s = rlist(r); const v = s.rel.length / s.L; return mk(r, `${s.txt} Find the precision.`, f4(v), [f4(s.rel.length / s.R), f4(s.R / s.L), f4(1 - v)], `Precision = relevant retrieved ÷ retrieved = ${s.rel.length}/${s.L} = ${f4(v)}.`, "Precision"); },
    function recall(r) { const s = rlist(r); const v = s.rel.length / s.R; return mk(r, `${s.txt} Find the recall.`, f4(v), [f4(s.rel.length / s.L), f4(s.R / s.L), f4(s.rel.length / (s.R + s.L))], `Recall = relevant retrieved ÷ relevant in the collection = ${s.rel.length}/${s.R} = ${f4(v)}.`, "Recall"); },
    function patk(r) { const s = rlist(r); const k = ri(r, 2, Math.min(5, s.L)); const h = s.rel.filter((x) => x <= k).length; return mk(r, `${s.txt} Find P@${k}.`, f4(h / k), [f4(h / s.R), f4(s.rel.length / k > 1 ? 1 : s.rel.length / k), f4(h / s.L)], `Top ${k} contains ${h} relevant. P@${k} = ${h}/${k} = ${f4(h / k)}.`, "Precision at k"); },
    function ratk(r) { const s = rlist(r); const k = ri(r, 3, s.L); const h = s.rel.filter((x) => x <= k).length; return mk(r, `${s.txt} Find R@${k}.`, f4(h / s.R), [f4(h / k), f4(s.rel.length / s.R), f4(h / s.L)], `Top ${k} contains ${h} relevant. R@${k} = ${h} ÷ total relevant ${s.R} = ${f4(h / s.R)}.`, "Recall at k"); },
    function ap(r) { const s = rlist(r); const ps = s.rel.map((x, i) => (i + 1) / x), sum = ps.reduce((a, b) => a + b, 0);
      return mk(r, `${s.txt} Find the Average Precision (lecture method).`, f4(sum / s.rel.length), [f4(sum / s.R), f4(sum / s.L), f4(s.rel.length / s.L)],
        `Precision at each relevant rank: ${s.rel.map((x, i) => `${i + 1}/${x}`).join(", ")}. Sum = ${f4(sum)}. AP = sum ÷ relevant retrieved (${s.rel.length}) = ${f4(sum / s.rel.length)}.`, "Average precision"); },
    function f1(r) { const p = pick(r, [0.4, 0.5, 0.6, 0.75, 0.8, 0.9]), q = pick(r, [0.3, 0.5, 0.6, 0.7, 0.9]); const v = 2 * p * q / (p + q);
      return mk(r, `Precision = ${p}, recall = ${q}. Find F1.`, f4(v), [f4((p + q) / 2), f4(p * q), f4(2 * p * q)], `F1 = 2PR/(P + R) = 2 × ${p} × ${q}/(${p} + ${q}) = ${f4(v)}.`, "F1 score"); },
    function mrr(r) { const ks = [ri(r, 1, 5), ri(r, 1, 5), ri(r, 1, 6)]; const v = ks.reduce((a, k) => a + 1 / k, 0) / 3;
      return mk(r, `For 3 queries the first relevant result is at ranks ${ks.join(", ")}. Find the MRR.`, f4(v), [f4(3 / ks.reduce((a, b) => a + b, 0)), f4(ks.reduce((a, k) => a + 1 / k, 0)), f4(1 / Math.min(...ks))],
        `MRR = (1/3)(${ks.map((k) => `1/${k}`).join(" + ")}) = ${f4(v)}.`, "Mean reciprocal rank"); },
    function ndcg(r) { const rel = Array.from({ length: 4 }, () => ri(r, 0, 3)); if (!rel.some((x) => x)) rel[0] = 2;
      const dcg = (a) => a.reduce((s, x, i) => s + x / Math.log2(i + 2), 0); const ideal = rel.slice().sort((a, b) => b - a), v = dcg(rel) / dcg(ideal);
      return mk(r, `Graded relevance of the top 4 results: ${rel.join(", ")}. Find NDCG@4 (DCG = Σ relᵢ/log₂(i + 1)).`, f4(v), [f4(dcg(rel)), f4(rel.reduce((a, b) => a + b, 0) / 12), f4(Math.min(1, v + 0.08))],
        `DCG = ${f4(dcg(rel))}; ideal order ${ideal.join(", ")} gives IDCG = ${f4(dcg(ideal))}. NDCG = ${f4(dcg(rel))}/${f4(dcg(ideal))} = ${f4(v)}.`, "NDCG"); },
  ];

  // ======================= DA1002 · Counting and probability =======================
  const P_ = (n, r) => fact(n) / fact(n - r);
  const big = (x) => Math.round(x).toLocaleString("en-US");
  const WORDS = ["BANANA", "LETTER", "STATISTICS", "COMMITTEE", "PEPPER", "SUCCESS", "BALLOON", "ASSESS", "MATHEMATICS", "PROBABILITY", "COLOMBO", "ACCOUNTANT", "REFERENCE", "TATTOO"];
  const D02 = [
    function arrange(r) {
      const w = pick(r, WORDS), cnt = {}; for (const ch of w) cnt[ch] = (cnt[ch] || 0) + 1;
      const reps = Object.entries(cnt).filter(([, v]) => v > 1), den = reps.reduce((a, [, v]) => a * fact(v), 1), v = fact(w.length) / den;
      const maxr = Math.max(...reps.map(([, v]) => v));
      return mk(r, `In how many different ways can the letters of the word <b>${w}</b> be arranged in a line?`, big(v), [big(fact(w.length)), big(fact(w.length) / fact(maxr)), big(v / 2 > 1 ? v * 2 : v + 1)],
        `${w.length} letters with repeats ${reps.map(([c, v]) => `${c}×${v}`).join(", ")}: ${w.length}!/(${reps.map(([, v]) => `${v}!`).join(" ")}) = ${big(v)}.`, "Arrangements with repeated letters");
    },
    function ring(r) {
      const n = ri(r, 4, 9), brace = pick(r, [0, 1]); const v = brace ? fact(n - 1) / 2 : fact(n - 1);
      return mk(r, brace ? `In how many ways can ${n} different beads be arranged on a bracelet (it can be turned over)?` : `In how many ways can ${n} people sit around a round table?`, big(v),
        [big(fact(n)), big(brace ? fact(n - 1) : fact(n - 1) / 2), big(fact(n) / 2)],
        brace ? `Ring that can be flipped: (n − 1)!/2 = ${n - 1}!/2 = ${big(v)}.` : `Ring: fix one person, arrange the rest: (n − 1)! = ${n - 1}! = ${big(v)}.`, "Circular arrangements");
    },
    function perm(r) {
      const n = ri(r, 6, 25), k = ri(r, 2, 4), posts = ["president", "vice president", "secretary", "treasurer"].slice(0, k).join(", ");
      return mk(r, `A club has ${n} members. In how many ways can a ${posts} be chosen (one person per post)?`, big(P_(n, k)), [big(C(n, k)), big(n ** k), big(fact(k) * n)],
        `Order matters (different posts): ⁿPᵣ = ${n}!/(${n} − ${k})! = ${big(P_(n, k))}.`, "Permutations");
    },
    function comb(r) {
      const n = ri(r, 6, 20), k = ri(r, 2, 5);
      return mk(r, `A committee of ${k} is chosen from ${n} people. How many different committees are possible?`, big(C(n, k)), [big(P_(n, k)), big(C(n, k - 1)), big(fact(n) / fact(k))],
        `Order does not matter: ⁿCᵣ = ${n}!/(${k}! ${n - k}!) = ${big(C(n, k))}.`, "Combinations");
    },
    function combMix(r) {
      const M = ri(r, 4, 9), W = ri(r, 4, 9), a = ri(r, 1, 3), b = ri(r, 1, 3); const v = C(M, a) * C(W, b);
      return mk(r, `From ${M} men and ${W} women, a team of ${a} men and ${b} women is chosen. How many teams are possible?`, big(v), [big(C(M + W, a + b)), big(C(M, a) + C(W, b)), big(P_(M, a) * P_(W, b))],
        `Two-step choice – multiply: ${M}C${a} × ${W}C${b} = ${C(M, a)} × ${C(W, b)} = ${big(v)}.`, "Combinations · two groups");
    },
    function venn(r) {
      const N = ri(r, 40, 120), a = ri(r, 10, Math.floor(N / 2)), b = ri(r, 10, Math.floor(N / 2)), c = ri(r, 2, Math.min(a, b) - 1); const u = a + b - c;
      const ask = pick(r, ["or", "neither", "only"]);
      const v = ask === "or" ? u / N : ask === "neither" ? (N - u) / N : (a - c) / N;
      return mk(r, `Of ${N} students, ${a} study French, ${b} study German and ${c} study both. A student is chosen at random. Find P(${ask === "or" ? "French or German" : ask === "neither" ? "neither language" : "French only"}).`, f4(v),
        [f4((a + b) / N), f4(ask === "or" ? (N - u) / N : u / N), f4(c / N)],
        `n(F ∪ G) = ${a} + ${b} − ${c} = ${u}. ${ask === "or" ? `P = ${u}/${N}` : ask === "neither" ? `Neither = ${N} − ${u} = ${N - u}, P = ${N - u}/${N}` : `French only = ${a} − ${c} = ${a - c}, P = ${a - c}/${N}`} = ${f4(v)}.`, "Sets and Venn diagrams");
    },
    function addRule(r) {
      const pa = ri(r, 20, 60) / 100, pb = ri(r, 20, 60) / 100, pab = ri(r, 5, Math.round(Math.min(pa, pb) * 100) - 2) / 100; const v = pa + pb - pab;
      return mk(r, `P(A) = ${pa}, P(B) = ${pb} and P(A ∩ B) = ${pab}. Find P(A ∪ B).`, f4(v), [f4(pa + pb), f4(pa * pb), f4(1 - v)], `Addition rule: P(A ∪ B) = P(A) + P(B) − P(A ∩ B) = ${f4(v)}.`, "Addition rule");
    },
    function cond(r) {
      const pb = ri(r, 30, 80) / 100, pab = ri(r, 5, Math.round(pb * 100) - 5) / 100; const v = pab / pb;
      return mk(r, `P(A ∩ B) = ${pab} and P(B) = ${pb}. Find P(A | B).`, f4(v), [f4(pab * pb), f4(pb / pab > 1 ? pab : pb / pab), f4(pab)], `P(A | B) = P(A ∩ B)/P(B) = ${pab}/${pb} = ${f4(v)}.`, "Conditional probability");
    },
    function indep(r) {
      const pa = ri(r, 10, 80) / 100, pb = ri(r, 10, 80) / 100, ask = pick(r, ["and", "or"]); const v = ask === "and" ? pa * pb : pa + pb - pa * pb;
      return mk(r, `A and B are independent with P(A) = ${pa} and P(B) = ${pb}. Find P(A ${ask === "and" ? "∩" : "∪"} B).`, f4(v), ask === "and" ? [f4(pa + pb - pa * pb), f4(Math.min(pa, pb)), f4((pa + pb) / 2)] : [f4(pa * pb), f4(Math.min(1, pa + pb)), f4(1 - pa * pb)],
        ask === "and" ? `Independent: P(A ∩ B) = P(A)P(B) = ${f4(v)}.` : `P(A ∪ B) = P(A) + P(B) − P(A)P(B) = ${f4(v)}.`, "Independence");
    },
    function noReplace(r) {
      const red = ri(r, 3, 8), blue = ri(r, 3, 8), n = red + blue; const v = red / n * (red - 1) / (n - 1);
      return mk(r, `A bag has ${red} red and ${blue} blue balls. Two are drawn WITHOUT replacement. Find P(both red).`, f4(v), [f4((red / n) ** 2), f4(red / n * red / (n - 1)), f4(C(red, 2) / (n * n))],
        `Multiplication rule: ${red}/${n} × ${red - 1}/${n - 1} = ${f4(v)}. (Same as ${red}C2/${n}C2.)`, "Multiplication rule · without replacement");
    },
    function dice(r) {
      const s = ri(r, 3, 11); let k = 0; for (let a = 1; a <= 6; a++) for (let b = 1; b <= 6; b++) if (a + b === s) k++;
      return mk(r, `Two fair dice are thrown. Find P(the total is ${s}).`, f4(k / 36), [f4(1 / 11), f4((k + 1) / 36), f4(k / 12)], `${k} of the 36 equally likely outcomes give ${s}: P = ${k}/36 = ${f4(k / 36)}.`, "Classical probability");
    },
    function bayes(r) {
      const sh = pick(r, [[50, 30, 20], [40, 35, 25], [60, 25, 15], [45, 30, 25]]), dr = [ri(r, 1, 4), ri(r, 2, 5), ri(r, 3, 7)]; const parts = sh.map((s, i) => s / 100 * dr[i] / 100), tot = parts.reduce((a, b) => a + b, 0);
      const j = ri(r, 0, 2), M = ["A", "B", "C"], v = parts[j] / tot;
      return mk(r, `Machines A, B, C make ${sh.join("%, ")}% of the items with defect rates ${dr.join("%, ")}%. An item is defective. Find P(it came from machine ${M[j]}).`, f4(v), [f4(parts[j]), f4(dr[j] / 100), f4(sh[j] / 100)],
        `P(D) = ${parts.map((p) => f4(p)).join(" + ")} = ${f4(tot)}. Bayes: P(${M[j]} | D) = ${f4(parts[j])}/${f4(tot)} = ${f4(v)}.`, "Total probability and Bayes");
    },
    function disease(r) {
      const prev = pick(r, [0.5, 1, 2, 5, 10]) / 100, sens = pick(r, [90, 95, 98, 99]) / 100, fp = pick(r, [2, 5, 8, 10]) / 100;
      const pp = sens * prev + fp * (1 - prev), v = sens * prev / pp;
      return mk(r, `A disease affects ${num(prev * 100)}% of people. A test detects ${num(sens * 100)}% of cases and gives ${num(fp * 100)}% false positives. A person tests positive. Find P(they have the disease).`, f4(v), [f4(sens), f4(pp), f4(1 - fp)],
        `P(+) = ${sens}×${prev} + ${fp}×${num(1 - prev)} = ${f4(pp)}. P(D | +) = ${f4(sens * prev)}/${f4(pp)} = ${f4(v)} – low because the disease is rare.`, "Bayes · medical test");
    },
  ];

  // ======================= DA1005 · Excel functions =======================
  const xl = (f) => `<code>${f}</code>`;
  const xnum = (x) => { if (Math.abs(x) < 1e-12) return "0"; const s = (+x.toFixed(10)).toString(); return s.replace(/^-/, "−"); };
  const rUp = (x, d) => { const f = 10 ** d, v = Math.abs(x) * f; return Math.sign(x) * Math.ceil(v - 1e-9) / f; };
  const rDn = (x, d) => { const f = 10 ** d, v = Math.abs(x) * f; return Math.sign(x) * Math.floor(v + 1e-9) / f; };
  const rNr = (x, d) => { const f = 10 ** d, v = Math.abs(x) * f; return Math.sign(x) * Math.floor(v + 0.5 + 1e-9) / f; };
  const TXT = ["Statistics", "Analytics", "Colombo", "Database", "Spreadsheet", "University", "Probability", "Microsoft Excel"];
  const NAMES = ["kate garden", "nimal perera", "data analytics", "sri lanka", "applied data"];
  const findCS = (s, t, st = 1) => { const i = t.indexOf(s, st - 1); return i < 0 ? "#VALUE!" : String(i + 1); };
  const findCI = (s, t, st = 1) => { const i = t.toLowerCase().indexOf(s.toLowerCase(), st - 1); return i < 0 ? "#VALUE!" : String(i + 1); };
  const ymd = (d) => `${d.getUTCFullYear()}/${String(d.getUTCMonth() + 1).padStart(2, "0")}/${String(d.getUTCDate()).padStart(2, "0")}`;
  const UTC = (y, m, d) => new Date(Date.UTC(y, m - 1, d));
  const D05 = [
    function textFn(r) {
      const w = pick(r, TXT), L = w.length, kind = pick(r, ["LEFT", "RIGHT", "MID", "LEN"]);
      if (kind === "LEN") return mk(r, `What does ${xl(`=LEN("${w}")`)} return?`, String(L), [String(L - 1), String(L + 1), String(w.replace(/ /g, "").length === L ? L - 2 : w.replace(/ /g, "").length)], `LEN counts every character${w.includes(" ") ? " – including the space" : ""}: ${L}.`, "Text · LEN");
      if (kind === "MID") { const s = ri(r, 2, L - 3), n = ri(r, 2, Math.min(4, L - s)); const v = w.substr(s - 1, n);
        return mk(r, `What does ${xl(`=MID("${w}",${s},${n})`)} return?`, v, [w.substr(s, n), w.substr(s - 2, n), w.substr(s - 1, n + 1)], `MID starts AT character ${s} and takes ${n}: "${v}".`, "Text · MID"); }
      const n = ri(r, 2, 5), v = kind === "LEFT" ? w.slice(0, n) : w.slice(L - n);
      return mk(r, `What does ${xl(`=${kind}("${w}",${n})`)} return?`, v, [kind === "LEFT" ? w.slice(L - n) : w.slice(0, n), kind === "LEFT" ? w.slice(0, n - 1) : w.slice(L - n + 1), kind === "LEFT" ? w.slice(0, n + 1) : w.slice(L - n - 1)],
        `${kind} takes ${n} characters from the ${kind === "LEFT" ? "start" : "end"}: "${v}".`, "Text · LEFT / RIGHT");
    },
    function caseFn(r) {
      const t = pick(r, NAMES), k = pick(r, ["PROPER", "UPPER"]); const v = k === "UPPER" ? t.toUpperCase() : t.replace(/\b\w/g, (c) => c.toUpperCase());
      return mk(r, `What does ${xl(`=${k}("${t}")`)} return?`, v, [k === "UPPER" ? t.replace(/\b\w/g, (c) => c.toUpperCase()) : t.toUpperCase(), t.charAt(0).toUpperCase() + t.slice(1), t],
        `${k === "UPPER" ? "UPPER makes every letter capital" : "PROPER capitalises the first letter of each word"}: "${v}".`, "Text · UPPER / PROPER");
    },
    function findFn(r) {
      const t = pick(r, ["Data Analytics", "Marco Alan Jones", "Applied Data Analysis", "Sri Lanka Airlines"]), ch = pick(r, ["a", "A", "n", "l"]), k = pick(r, ["FIND", "SEARCH"]);
      const v = k === "FIND" ? findCS(ch, t) : findCI(ch, t), other = k === "FIND" ? findCI(ch, t) : findCS(ch, t);
      return mk(r, `What does ${xl(`=${k}("${ch}","${t}")`)} return?`, v, [other, v === "#VALUE!" ? "0" : "#VALUE!", v === "#VALUE!" ? "1" : String(+v + 1)],
        `${k} gives the position of the first match – ${k === "FIND" ? "FIND is case-sensitive" : "SEARCH ignores case"}: ${v}.`, "Text · FIND vs SEARCH");
    },
    function substFn(r) {
      const w = pick(r, ["Statistics", "Mississippi", "Assessment", "Committee", "Probability"]), chars = [...new Set(w.toLowerCase().split(""))].filter((c) => w.split(c).length > 2);
      const c = pick(r, chars.length ? chars : ["s"]), nth = pick(r, [0, 2]); let v;
      if (nth) { let k = 0; v = w.replace(new RegExp(c, "g"), (m) => (++k === nth ? "#" : m)); } else v = w.split(c).join("#");
      let k1 = 0; const firstOnly = w.replace(new RegExp(c, "g"), (m) => (++k1 === 1 ? "#" : m));
      const nthOf = (k) => { let q = 0; return w.replace(new RegExp(c, "g"), (m) => (++q === k ? "#" : m)); };
      const lastOnly = (() => { const i = w.lastIndexOf(c); return w.slice(0, i) + "#" + w.slice(i + 1); })();
      return mk(r, `What does ${xl(`=SUBSTITUTE("${w}","${c}","#"${nth ? `,${nth}` : ""})`)} return?`, v,
        [nth ? w.split(c).join("#") : firstOnly, w.replace(new RegExp(c, "gi"), "#"), nth ? nthOf(1) : lastOnly, nthOf(nth ? nth + 1 : 2), nth ? lastOnly : nthOf(3), w],
        nth ? `Only occurrence number ${nth} of "${c}" is replaced: "${v}".` : `Every "${c}" (case-sensitive) is replaced: "${v}".`, "Text · SUBSTITUTE");
    },
    function replFn(r) {
      const t = pick(r, ["ABCDEFGH", "2026-DA-1005", "Excel2024", "LKR15000"]), s = ri(r, 2, 4), n = ri(r, 1, 3), nw = pick(r, ["x", "##", "new"]);
      const v = t.slice(0, s - 1) + nw + t.slice(s - 1 + n);
      return mk(r, `What does ${xl(`=REPLACE("${t}",${s},${n},"${nw}")`)} return?`, v, [t.slice(0, s) + nw + t.slice(s + n), t.slice(0, s - 1) + nw + t.slice(s - 1), t.slice(0, s - 1) + nw + t.slice(s - 1 + n + 1)],
        `REPLACE removes ${n} character(s) starting at position ${s} and puts "${nw}" there: "${v}".`, "Text · REPLACE");
    },
    function roundFn(r) {
      const x = pick(r, [1, 1, 1, -1]) * (ri(r, 1000, 99999) / 100 + ri(r, 0, 9) / 1000), d = pick(r, [2, 1, 0, -1, -2]), k = pick(r, ["ROUND", "ROUNDUP", "ROUNDDOWN"]);
      const fn = { ROUND: rNr, ROUNDUP: rUp, ROUNDDOWN: rDn }, v = fn[k](x, d), xs = xnum(x).replace("−", "-");
      const others = ["ROUND", "ROUNDUP", "ROUNDDOWN"].filter((f) => f !== k).map((f) => xnum(fn[f](x, d)));
      return mk(r, `What does ${xl(`=${k}(${xs},${d})`)} return?`, xnum(v), [...others, xnum(fn[k](x, d + 1)), xnum(Math.trunc(x))],
        `${k === "ROUND" ? "Normal rounding" : k === "ROUNDUP" ? "ROUNDUP always goes AWAY from zero" : "ROUNDDOWN always goes TOWARDS zero"}; ${d >= 0 ? `${d} decimal place(s)` : `${d} means to the nearest ${10 ** -d}`}: ${xnum(v)}.`, "Number · ROUND family");
    },
    function ceilFn(r) {
      const k = pick(r, ["CEILING", "FLOOR", "INT"]);
      if (k === "INT") { const x = pick(r, [1, -1]) * (ri(r, 11, 99) / 10); const v = Math.floor(x); return mk(r, `What does ${xl(`=INT(${xnum(x).replace("−", "-")})`)} return?`, xnum(v), [xnum(Math.trunc(x) === v ? v + 1 : Math.trunc(x)), xnum(Math.round(x)), xnum(Math.ceil(x) === v ? v - 1 : Math.ceil(x))].filter((o) => o !== xnum(v)), `INT rounds DOWN to the integer below – for negatives that is further from zero: ${xnum(v)}.`, "Number · INT"); }
      const m = pick(r, [5, 10, 30, 50, 100]), x = ri(r, 11, 999) + (pick(r, [0, 1]) ? ri(r, 1, 9) / 10 : 0); const v = k === "CEILING" ? Math.ceil(x / m - 1e-9) * m : Math.floor(x / m + 1e-9) * m;
      return mk(r, `What does ${xl(`=${k}(${xnum(x)},${m})`)} return?`, xnum(v), [xnum(k === "CEILING" ? Math.floor(x / m) * m : Math.ceil(x / m) * m), xnum(Math.round(x / m) * m === v ? v + m : Math.round(x / m) * m), xnum(x)],
        `${k} goes ${k === "CEILING" ? "UP" : "DOWN"} to a multiple of ${m}: ${xnum(v)}.`, "Number · CEILING / FLOOR");
    },
    function ifFn(r) {
      const kind = pick(r, ["pass", "grade", "and"]);
      if (kind === "pass") { const pm = pick(r, [40, 50, 60]), m = ri(r, pm - 10, pm + 10); const v = m >= pm ? "Pass" : "Fail";
        return mk(r, `A2 contains ${m}. What does ${xl(`=IF(A2>=${pm},"Pass","Fail")`)} return?`, v, [v === "Pass" ? "Fail" : "Pass", "TRUE", "#NAME?"], `${m} ${m >= pm ? "≥" : "<"} ${pm}, so the ${m >= pm ? "TRUE" : "FALSE"} value is returned: ${v}.`, "Logical · IF"); }
      if (kind === "grade") { const m = ri(r, 10, 99); const v = m >= 75 ? "A" : m >= 50 ? "B" : m >= 30 ? "C" : "D";
        return mk(r, `E2 contains ${m}. What does ${xl('=IF(E2>=75,"A",IF(E2>=50,"B",IF(E2>=30,"C","D")))')} return?`, v, ["A", "B", "C", "D"].filter((g) => g !== v), `Tests run left to right; the first true test wins: ${m} → ${v}.`, "Logical · nested IF"); }
      const a = ri(r, 14, 30), y = pick(r, ["Y", "N"]), op = pick(r, ["AND", "OR"]); const t = op === "AND" ? (a >= 18 && y === "Y") : (a >= 18 || y === "Y"); const v = t ? "OK" : "No";
      return mk(r, `B2 = ${a} and C2 = "${y}". What does ${xl(`=IF(${op}(B2>=18,C2="Y"),"OK","No")`)} return?`, v, [v === "OK" ? "No" : "OK", "TRUE", "FALSE"],
        `${op}: B2>=18 is ${a >= 18 ? "TRUE" : "FALSE"}, C2="Y" is ${y === "Y" ? "TRUE" : "FALSE"} → ${op} gives ${t ? "TRUE" : "FALSE"} → "${v}".`, "Logical · AND / OR");
    },
    function countIf(r) {
      const g = Array.from({ length: 6 }, () => pick(r, ["M", "F"])), s = Array.from({ length: 6 }, () => ri(r, 40, 95)), cut = pick(r, [50, 60, 70, 80]);
      const tbl = `A2:A7 (gender) = ${g.join(", ")}; B2:B7 (score) = ${s.join(", ")}.`, kind = pick(r, ["count", "sumif", "avgif", "countifs"]);
      if (kind === "count") { const v = s.filter((x) => x > cut).length; return mk(r, `${tbl} What does ${xl(`=COUNTIF(B2:B7,">${cut}")`)} return?`, String(v), [String(s.filter((x) => x >= cut).length === v ? v + 1 : s.filter((x) => x >= cut).length), String(6 - v), String(s.filter((x) => x > cut).reduce((a, b) => a + b, 0))], `Scores above ${cut}: ${s.filter((x) => x > cut).join(", ") || "none"} → ${v}.`, "COUNTIF"); }
      if (kind === "sumif") { const v = s.filter((_, i) => g[i] === "F").reduce((a, b) => a + b, 0); return mk(r, `${tbl} What does ${xl('=SUMIF(A2:A7,"F",B2:B7)')} return?`, String(v), [String(s.filter((_, i) => g[i] === "M").reduce((a, b) => a + b, 0)), String(g.filter((x) => x === "F").length), String(s.reduce((a, b) => a + b, 0))], `Add the scores in rows where A is "F": ${v}.`, "SUMIF"); }
      if (kind === "avgif") { const f = s.filter((_, i) => g[i] === "M"); if (!f.length) return D05[8](r); const v = f.reduce((a, b) => a + b, 0) / f.length;
        return mk(r, `${tbl} What does ${xl('=AVERAGEIF(A2:A7,"M",B2:B7)')} return (2 d.p.)?`, f2(v), [f2(s.reduce((a, b) => a + b, 0) / 6), f2(f.reduce((a, b) => a + b, 0) / 6), f2(v + 1)], `Average of the "M" scores ${f.join(", ")}: ${f2(v)}.`, "AVERAGEIF"); }
      const v = s.filter((x, i) => g[i] === "F" && x >= cut).length;
      return mk(r, `${tbl} What does ${xl(`=COUNTIFS(A2:A7,"F",B2:B7,">=${cut}")`)} return?`, String(v), [String(g.filter((x) => x === "F").length), String(s.filter((x) => x >= cut).length), String(v + 1)].filter((o) => o !== String(v)), `Both conditions must hold (female AND score ≥ ${cut}): ${v}.`, "COUNTIFS");
    },
    function refs(r) {
      const col = (c) => String.fromCharCode(64 + c);
      // two references in C1, each with its own $ pattern; the first always has a relative row so the copy changes something
      const R = [{ c: 1, r: 1, fc: pick(r, [0, 1]), fr: 0 }, { c: 2, r: pick(r, [1, 2]), fc: pick(r, [0, 1]), fr: pick(r, [0, 1]) }];
      if (!R[0].fc && !R[1].fc && !R[1].fr) R[1][pick(r, ["fc", "fr"])] = 1;      // always at least one $
      const dc = ri(r, 0, 2), dr = ri(r, 1, 4), target = `${col(3 + dc)}${1 + dr}`;
      const one = (x, mc, mr, showFix = true) => `${showFix && x.fc ? "$" : ""}${col(x.c + mc)}${showFix && x.fr ? "$" : ""}${x.r + mr}`;
      const f = (fn) => "=" + R.map(fn).join("*");
      const base = f((x) => one(x, 0, 0)), ans = f((x) => one(x, x.fc ? 0 : dc, x.fr ? 0 : dr));
      const wrong = [f((x) => one(x, dc, dr)), base, f((x) => one(x, x.fr ? 0 : dc, x.fc ? 0 : dr)), f((x) => one(x, 0, dr)), f((x) => one(x, dc, 0)), f((x) => one(x, x.fc ? 0 : dc, x.fr ? 0 : dr, false)), f((x) => one(x, x.fc ? dc : 0, x.fr ? dr : 0)), f((x) => one(x, dc + 1, dr)), f((x) => one(x, dc, dr + 1))];
      return mk(r, `C1 contains ${xl(base)}. It is copied to ${target}. What formula does ${target} contain?`, xl(ans), wrong.map(xl),
        `Copying moves ${dc} column(s) right and ${dr} row(s) down. A $ freezes the part right after it (column or row); everything else shifts. Result: ${ans}.`, "Cell references ($)");
    },
    function dates(r) {
      const y1 = ri(r, 1990, 2005), m1 = ri(r, 1, 12), d1 = ri(r, 1, 28), y2 = ri(r, 2020, 2026), m2 = ri(r, 1, 12), d2 = ri(r, 1, 28), k = pick(r, ["DATEDIF", "DAYS", "EDATE", "EOMONTH", "WEEKDAY"]);
      if (k === "DATEDIF") { let v = y2 - y1; if (m2 < m1 || (m2 === m1 && d2 < d1)) v--;
        return mk(r, `What does ${xl(`=DATEDIF(DATE(${y1},${m1},${d1}),DATE(${y2},${m2},${d2}),"y")`)} return?`, String(v), [String(y2 - y1 === v ? v + 1 : y2 - y1), String(v - 1), String(v * 12)], `"y" counts COMPLETE years: from ${d1}/${m1}/${y1} to ${d2}/${m2}/${y2} is ${v} full years.`, "Dates · DATEDIF (age)"); }
      if (k === "DAYS") { const a = UTC(y2, m1, d1), v = ri(r, 10, 200), b = UTC(y2, m1, d1 + v);
        return mk(r, `What does ${xl(`=DATE(${b.getUTCFullYear()},${b.getUTCMonth() + 1},${b.getUTCDate()})-DATE(${y2},${m1},${d1})`)} return?`, String(v), [String(v + 1), String(v - 1), String(Math.abs(v - 30))].filter((o) => o !== String(v)), `Dates are serial numbers (days), so subtracting gives the number of days: ${v}.`, "Dates · subtracting dates"); }
      if (k === "EDATE") { const n = pick(r, [-4, -2, 1, 3, 6]), s = UTC(y2, m1, d1), e = UTC(y2, m1 + n, d1);
        return mk(r, `What date does ${xl(`=EDATE("${ymd(s)}",${n})`)} give (format yyyy/mm/dd)?`, ymd(e), [ymd(UTC(y2, m1 - n, d1)), ymd(UTC(y2, m1, d1 + n)), ymd(UTC(y2, m1 + n + 1, 0))], `EDATE moves ${Math.abs(n)} month(s) ${n > 0 ? "forward" : "back"}, same day: ${ymd(e)}.`, "Dates · EDATE"); }
      if (k === "EOMONTH") { const n = pick(r, [0, 1, 2, -1]), s = UTC(y2, m1, d1), e = UTC(y2, m1 + n + 1, 0);
        return mk(r, `What date does ${xl(`=EOMONTH("${ymd(s)}",${n})`)} give (format yyyy/mm/dd)?`, ymd(e), [ymd(UTC(y2, m1 + n, 1)), ymd(UTC(y2, m1 + n, d1)), ymd(UTC(y2, m1 + n + 2, 0))], `EOMONTH gives the LAST day of the month ${n} month(s) away: ${ymd(e)}.`, "Dates · EOMONTH"); }
      const s = UTC(y2, m1, d1), v = s.getUTCDay() + 1, names = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
      return mk(r, `${ymd(s)} is a ${names[s.getUTCDay()]}. What does ${xl(`=WEEKDAY("${ymd(s)}")`)} return?`, String(v), [String(v === 7 ? 6 : v + 1), String(s.getUTCDay() === 0 ? 7 : s.getUTCDay()), String(v === 1 ? 2 : v - 1)].filter((o) => o !== String(v)),
        `By default WEEKDAY numbers Sunday = 1 … Saturday = 7, so ${names[s.getUTCDay()]} = ${v}.`, "Dates · WEEKDAY");
    },
  ];

  window.ADA_GEN = { DA1011: { share: 0.6, list: D11 }, DA1013: { share: 0.6, list: D13 }, DA1014: { share: 0.4, list: D14 }, DA1002: { share: 0.6, list: D02 }, DA1005: { share: 0.6, list: D05 } };
  window.ADA_GEN_TEST = { phi, zfor };
})();
