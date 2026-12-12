// Tiện ích dùng chung cho engine và bộ sinh bài (phạm vi toàn cục)
const rnd = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
const pick = arr => arr[Math.floor(Math.random() * arr.length)];
const shuffle = arr => { const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const math = el => { try { renderMathInElement(el, { delimiters: [{ left: '$$', right: '$$', display: true }, { left: '$', right: '$', display: false }], throwOnError: false }); } catch (e) {} };
const today = () => { const d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
const fmt = x => { if (Math.abs(x - Math.round(x)) < 1e-9) return String(Math.round(x)); for (const q of [2, 3, 4, 5, 6, 8]) { const p = x * q; if (Math.abs(p - Math.round(p)) < 1e-9) return (Math.round(p) < 0 ? '-' : '') + '\\tfrac{' + Math.abs(Math.round(p)) + '}{' + q + '}'; } if (Math.abs(x * 10 - Math.round(x * 10)) < 1e-9) return x.toFixed(1).replace('.', '{,}'); return x.toFixed(3).replace('.', '{,}'); };
const pm = M => '\\begin{pmatrix}' + M.map(r => r.map(fmt).join('&')).join('\\\\') + '\\end{pmatrix}';
const vec = v => pm(v.map(x => [x]));
const num = s => {
  s = String(s).trim().toLowerCase().replace(/,/g, '.').replace(/\s+/g, '').replace(/−/g, '-');
  if (!s) return NaN;
  s = s.replace(/√\(?([0-9.]+)\)?/g, 'Math.sqrt($1)').replace(/sqrt\(?([0-9.]+)\)?/g, 'Math.sqrt($1)').replace(/(\d)(Math)/g, '$1*$2').replace(/π|pi/g, 'Math.PI');
  if (!/^[0-9+\-*/().MathsqrPI]*$/.test(s)) return NaN;
  try { const v = Function('return (' + s + ')')(); return typeof v === 'number' && isFinite(v) ? v : NaN; } catch (e) { return NaN; }
};
const near = (a, b, t = 1e-6) => Math.abs(a - b) <= t;

