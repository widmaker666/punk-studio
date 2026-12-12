// Limiteur "true peak" avec anticipation (lookahead) pour Master Punk.
// Détecte les crêtes entre les échantillons (sur-échantillonnage x4),
// baisse le gain juste avant qu'elles arrivent, puis relâche doucement.
const TAPS = 16;
function makeFir() {
  const ph = [];
  for (let p = 1; p < 4; p++) {
    const h = new Float32Array(TAPS);
    for (let j = 0; j < TAPS; j++) {
      const d = j - 7 - p / 4;
      const s = d === 0 ? 1 : Math.sin(Math.PI * d) / (Math.PI * d);
      const w = 0.5 + 0.5 * Math.cos(Math.PI * d / 8.5);
      h[j] = s * w;
    }
    let sum = 0; for (let j = 0; j < TAPS; j++) sum += h[j];
    for (let j = 0; j < TAPS; j++) h[j] /= sum;
    ph.push(h);
  }
  return ph;
}

class TPLimiter extends AudioWorkletProcessor {
  static get parameterDescriptors() {
    return [
      { name: 'ceiling', defaultValue: -1.2, minValue: -6, maxValue: 0, automationRate: 'k-rate' },
      { name: 'release', defaultValue: 0.08, minValue: 0.01, maxValue: 1, automationRate: 'k-rate' },
    ];
  }
  constructor() {
    super();
    const L = (this.L = Math.max(8, Math.round(sampleRate * 0.005)));
    this.D = L + 7;
    this.fir = makeFir();
    this.hist = [new Float32Array(TAPS), new Float32Array(TAPS)];
    this.segPrev = 0;
    this.dl = [new Float32Array(this.D + 1), new Float32Array(this.D + 1)];
    this.dp = 0;
    this.cap = L + 2;
    this.qv = new Float64Array(this.cap);
    this.qi = new Float64Array(this.cap);
    this.qh = 0; this.qt = 0; this.n = 0;
    this.box = new Float64Array(L).fill(1);
    this.bp = 0; this.sum = L;
    this.env = 1;
  }
  process(inputs, outputs, params) {
    const inp = inputs[0], out = outputs[0];
    if (!out || !out.length) return true;
    const frames = out[0].length;
    const ceil = Math.pow(10, params.ceiling[0] / 20);
    const rc = 1 - Math.exp(-1 / (params.release[0] * sampleRate));
    const L = this.L, fir = this.fir, cap = this.cap;
    const in0 = inp && inp[0] ? inp[0] : null;
    const in1 = inp && inp[1] ? inp[1] : in0;
    for (let i = 0; i < frames; i++) {
      const x0 = in0 ? in0[i] : 0, x1 = in1 ? in1[i] : 0;
      let pk = 0, seg = 0;
      for (let c = 0; c < 2; c++) {
        const h = this.hist[c];
        h.copyWithin(0, 1); h[TAPS - 1] = c === 0 ? x0 : x1;
        const a = Math.abs(h[7]);
        if (a > pk) pk = a;
        for (let p = 0; p < 3; p++) {
          const f = fir[p]; let y = 0;
          for (let j = 0; j < TAPS; j++) y += f[j] * h[j];
          y = Math.abs(y); if (y > seg) seg = y;
        }
      }
      pk = Math.max(pk, seg, this.segPrev);
      this.segPrev = seg;
      const g = pk > ceil ? ceil / pk : 1;
      // minimum glissant (file monotone)
      const n = this.n++;
      while (this.qt !== this.qh && this.qv[(this.qt - 1 + cap) % cap] >= g) this.qt = (this.qt - 1 + cap) % cap;
      this.qv[this.qt] = g; this.qi[this.qt] = n; this.qt = (this.qt + 1) % cap;
      while (this.qi[this.qh] <= n - L) this.qh = (this.qh + 1) % cap;
      const hmin = this.qv[this.qh];
      // moyenne glissante -> montée douce mais garantie avant la crête
      this.sum += hmin - this.box[this.bp]; this.box[this.bp] = hmin; this.bp = (this.bp + 1) % L;
      if ((n & 4095) === 0) { let s = 0; for (let k = 0; k < L; k++) s += this.box[k]; this.sum = s; }
      const s = Math.min(1, this.sum / L);
      this.env = s < this.env ? s : this.env + (s - this.env) * rc;
      // ligne de retard du son
      const D = this.D, dp = this.dp, rp = (dp + 1) % (D + 1);
      this.dl[0][dp] = x0; this.dl[1][dp] = x1;
      const y0 = this.dl[0][rp] * this.env, y1 = this.dl[1][rp] * this.env;
      this.dp = rp;
      out[0][i] = y0;
      if (out[1]) out[1][i] = y1;
    }
    return true;
  }
}
registerProcessor('tp-limiter', TPLimiter);
