// ---------- bộ sinh bài tập (đáp án luôn do code tính) ----------
// Tiện ích riêng cho đại số tuyến tính
const mul = (A, B) => A.map(r => B[0].map((_, j) => r.reduce((s, x, k) => s + x * B[k][j], 0)));
const inv2 = P => { const d = P[0][0] * P[1][1] - P[0][1] * P[1][0]; return [[P[1][1] / d, -P[0][1] / d], [-P[1][0] / d, P[0][0] / d]]; };
const UNI = [[[1, 1], [0, 1]], [[1, 0], [1, 1]], [[2, 1], [1, 1]], [[1, 2], [1, 3]], [[1, -1], [1, 0]], [[1, 1], [1, 2]], [[2, 3], [1, 2]], [[1, 0], [-1, 1]]];
const conj = (P, D) => mul(mul(P, D), inv2(P)).map(r => r.map(x => Math.round(x * 1e9) / 1e9));
const twoEig = () => { let a = rnd(-3, 4), b = rnd(-3, 4); while (b === a) b = rnd(-3, 4); return [a, b]; };

const GEN = {
  eigcheck() {
    const [l1, l2] = twoEig(), P = pick(UNI), A = conj(P, [[l1, 0], [0, l2]]);
    const c1 = [P[0][0], P[1][0]], c2 = [P[0][1], P[1][1]], k = pick([1, 2, -1, 3]);
    const cs = rnd(0, 2), v = cs === 0 ? c1.map(x => k * x) : cs === 1 ? c2.map(x => k * x) : [c1[0] + c2[0], c1[1] + c2[1]];
    const Av = mul(A, v.map(x => [x])).map(r => r[0]);
    let other = l1 + l2; if (other === l1 || other === l2) other = Math.max(l1, l2) + 1;
    const ans = cs === 0 ? '$' + l1 + '$' : cs === 1 ? '$' + l2 + '$' : 'Không phải vectơ riêng';
    const o = shuffle(['$' + l1 + '$', '$' + l2 + '$', '$' + other + '$', 'Không phải vectơ riêng']);
    return { t: 'mcq', q: `$A=${pm(A)}$, $v=${vec(v)}$. $v$ có là vectơ riêng của $A$ không? Nếu có, trị riêng là bao nhiêu?`, o, a: o.indexOf(ans),
      e: `$Av=${vec(Av)}$. ` + (cs < 2 ? `Đây là $${cs === 0 ? l1 : l2}v$.` : 'Không phải bội của $v$.') };
  },
  eigvals2() {
    const [l1, l2] = twoEig(), A = conj(pick(UNI), [[l1, 0], [0, l2]]);
    const tr = l1 + l2, dt = l1 * l2;
    return { t: 'num', q: `Tìm hai trị riêng của $A=${pm(A)}$.`, _ans: [l1, l2], f: ['$\\lambda_1$', '$\\lambda_2$'], hint: 'Thứ tự tùy ý.',
      check: v => (near(v[0], l1) && near(v[1], l2)) || (near(v[0], l2) && near(v[1], l1)),
      e: `$\\operatorname{Tr}A=${tr}$, $\\det A=${dt}$ ⇒ $\\lambda^2-${tr < 0 ? '(' + tr + ')' : tr}\\lambda+${dt < 0 ? '(' + dt + ')' : dt}=0$ ⇒ $\\lambda=${l1},\\ ${l2}$.` };
  },
  charpoly2() {
    const A = [[rnd(-4, 5), rnd(-4, 5)], [rnd(-4, 5), rnd(-4, 5)]], tr = A[0][0] + A[1][1], dt = A[0][0] * A[1][1] - A[0][1] * A[1][0];
    return { t: 'num', q: `Viết đa thức đặc trưng của $A=${pm(A)}$ dưới dạng $\\lambda^2+p\\lambda+q$.`, _ans: [-tr, dt], f: ['$p$', '$q$'],
      check: v => near(v[0], -tr) && near(v[1], dt), e: `$p=-\\operatorname{Tr}A=${-tr}$, $q=\\det A=${dt}$.` };
  },
  eigvec() {
    const [l1, l2] = twoEig(), P = pick(UNI), A = conj(P, [[l1, 0], [0, l2]]), c = [P[0][0], P[1][0]];
    return { t: 'num', q: `$A=${pm(A)}$ có trị riêng $\\lambda=${l1}$. Nhập một vectơ riêng $v=(x,y)$ ứng với $\\lambda$.`, _ans: c, f: ['$x$', '$y$'], hint: 'Mọi bội khác 0 đều được chấp nhận.',
      check: v => { if (near(v[0], 0) && near(v[1], 0)) return false; const Av = mul(A, [[v[0]], [v[1]]]); return near(Av[0][0], l1 * v[0], 1e-6) && near(Av[1][0], l1 * v[1], 1e-6); },
      e: `Giải $(A-${l1}I)v=0$; một nghiệm là $v=${vec(c)}$.` };
  },
  iseig() {
    const [l1, l2] = twoEig(), A = conj(pick(UNI), [[l1, 0], [0, l2]]);
    const yes = Math.random() < 0.5; let c = yes ? pick([l1, l2]) : rnd(-4, 5); while (!yes && (c === l1 || c === l2)) c = rnd(-4, 5);
    const B = [[A[0][0] - c, A[0][1]], [A[1][0], A[1][1] - c]], d = B[0][0] * B[1][1] - B[0][1] * B[1][0];
    return { t: 'tf', q: `$\\lambda=${c}$ là một trị riêng của $A=${pm(A)}$.`, a: yes, e: `$\\det(A-${c < 0 ? '(' + c + ')' : c}I)=\\det${pm(B)}=${fmt(d)}$ ${yes ? '= 0 ⇒ đúng' : '≠ 0 ⇒ sai'}.` };
  },
  triang() {
    const d = [rnd(-3, 4), rnd(-3, 4), rnd(-3, 4)], A = [[d[0], rnd(-5, 5), rnd(-5, 5)], [0, d[1], rnd(-5, 5)], [0, 0, d[2]]];
    const set = a => '$\\{' + [...new Set(a)].sort((x, y) => x - y).join(',\\ ') + '\\}$';
    const ans = set(d), cand = [set(A[0]), set([A[0][2], A[1][2], A[2][2]]), set([d[0] + 1, d[1], d[2] - 1]), set([A[0][1], A[1][2], d[0]])].filter(x => x !== ans);
    const o = shuffle([ans, ...[...new Set(cand)].slice(0, 3)]);
    return { t: 'mcq', q: `Tập các trị riêng (phân biệt) của $A=${pm(A)}$ là:`, o, a: o.indexOf(ans), e: 'Ma trận tam giác trên: trị riêng là các phần tử đường chéo.' };
  },
  similartr() {
    const B = [[rnd(-3, 4), rnd(-3, 4)], [rnd(-3, 4), rnd(-3, 4)]], C = pick(UNI), A = conj(C, B);
    const tr = B[0][0] + B[1][1], dt = B[0][0] * B[1][1] - B[0][1] * B[1][0];
    return { t: 'num', q: `$A=CBC^{-1}$ với $B=${pm(B)}$ và $C=${pm(C)}$. Tìm $\\operatorname{Tr}A$ và $\\det A$ <b>mà không cần tính $A$</b>.`, _ans: [tr, dt], f: ['$\\operatorname{Tr}A$', '$\\det A$'],
      check: v => near(v[0], tr) && near(v[1], dt), e: `Đồng dạng giữ nguyên vết và định thức: $\\operatorname{Tr}A=\\operatorname{Tr}B=${tr}$, $\\det A=\\det B=${dt}$. (Thật vậy $A=${pm(A)}$.)` };
  },
  diagq() {
    const k = rnd(0, 4), a = rnd(-3, 4); let A, yes, why;
    if (k === 0) { let d = rnd(-3, 4); while (d === a) d = rnd(-3, 4); A = [[a, rnd(-4, 5)], [0, d]]; yes = true; why = 'Hai trị riêng phân biệt ⇒ chéo hóa được.'; }
    else if (k === 1) { A = [[a, pick([1, 2, -3])], [0, a]]; yes = false; why = `Trị riêng $${a}$ có bội đại số 2 nhưng không gian riêng chỉ là một đường thẳng.`; }
    else if (k === 2) { A = [[a, 0], [0, a]]; yes = true; why = 'Đây đã là ma trận chéo.'; }
    else if (k === 3) { const b = pick([1, 2, -1, 3]); A = [[a, -b], [b, a]]; yes = false; why = `Trị riêng $${a}\\pm${Math.abs(b)}i$ không thực ⇒ không chéo hóa được trên $\\mathbb{R}$.`; }
    else { const [l1, l2] = twoEig(); A = conj(pick(UNI), [[l1, 0], [0, l2]]); yes = true; why = `Trị riêng $${l1}$ và $${l2}$ phân biệt.`; }
    return { t: 'tf', q: `$A=${pm(A)}$ chéo hóa được trên $\\mathbb{R}$.`, a: yes, e: why };
  },
  power() {
    const a = pick([2, -1, 3, 1]); let b = pick([-1, 1, 2, -2]); while (b === a) b = pick([-1, 1, 2, -2]);
    const P = pick(UNI), D = [[a, 0], [0, b]], A = conj(P, D), n = rnd(3, 5);
    let M = [[1, 0], [0, 1]]; for (let i = 0; i < n; i++) M = mul(M, A);
    M = M.map(r => r.map(x => Math.round(x)));
    return { t: 'num', q: `$A=${pm(A)}=PDP^{-1}$ với $P=${pm(P)}$, $D=${pm(D)}$. Tính phần tử hàng 1, cột 1 của $A^{${n}}$.`, _ans: [M[0][0]], f: ['$(A^{' + n + '})_{11}$'],
      check: v => near(v[0], M[0][0]), e: `$A^{${n}}=PD^{${n}}P^{-1}$ với $D^{${n}}=${pm([[a ** n, 0], [0, b ** n]])}$, nên $A^{${n}}=${pm(M)}$.` };
  },
  geommult() {
    const l = rnd(-2, 3); let m = rnd(-2, 3); while (m === l) m = rnd(-2, 3);
    const x = pick([0, rnd(1, 4)]), A = [[l, x, rnd(-3, 3)], [0, l, rnd(-3, 3)], [0, 0, m]], g = x === 0 ? 2 : 1;
    return { t: 'num', q: `$A=${pm(A)}$. Với trị riêng $\\lambda=${l}$, tìm bội đại số và bội hình học.`, _ans: [2, g], f: ['bội đại số', 'bội hình học'],
      check: v => near(v[0], 2) && near(v[1], g), e: `$\\lambda=${l}$ xuất hiện 2 lần trên đường chéo ⇒ bội đại số 2. $A-${l < 0 ? '(' + l + ')' : l}I$ có hạng ${3 - g} ⇒ $\\dim E_\\lambda=${g}$. ${g === 1 ? 'Không chéo hóa được.' : 'Hai loại bội bằng nhau.'}` };
  },
  complexeig() {
    const a = rnd(-2, 3), b = pick([1, 2, 3]), A = conj(pick(UNI), [[a, -b], [b, a]]), r = Math.sqrt(a * a + b * b);
    return { t: 'num', q: `$A=${pm(A)}$ có cặp trị riêng phức $\\lambda=\\alpha\\pm\\beta i$ ($\\beta>0$). Tìm $\\alpha$, $\\beta$ và $|\\lambda|$.`, _ans: [a, b, r], f: ['$\\alpha$', '$\\beta$', '$|\\lambda|$'], hint: 'Có thể nhập dạng √5 hoặc 2.236.',
      check: v => near(v[0], a) && near(v[1], b) && near(v[2], r, 0.01), e: `$\\operatorname{Tr}A=${2 * a}$ ⇒ $\\alpha=${a}$; $\\det A=${a * a + b * b}=|\\lambda|^2$ ⇒ $|\\lambda|=\\sqrt{${a * a + b * b}}$, $\\beta=\\sqrt{${a * a + b * b}-${a * a}}=${b}$.` };
  },
  rotscale() {
    const [a, b, th] = pick([[1, 1, 45], [0, 1, 90], [-1, 1, 135], [-1, -1, 225], [0, -3, 270], [2, 2, 45], [1, -1, 315], [-2, 2, 135]]), r = Math.sqrt(a * a + b * b);
    return { t: 'num', q: `$${pm([[a, -b], [b, a]])}$ là ma trận quay-co giãn. Tìm góc quay $\\theta$ (độ, ngược chiều kim đồng hồ, trong $[0^\\circ,360^\\circ)$) và hệ số co giãn $r$.`, _ans: [th, r], f: ['$\\theta$ (độ)', '$r$'],
      check: v => near(((v[0] % 360) + 360) % 360, th, 0.5) && near(v[1], r, 0.01), e: `$(a,b)=(${a},${b})$ ⇒ $\\theta=${th}^\\circ$, $r=\\sqrt{${a * a + b * b}}\\approx${r.toFixed(3).replace('.', '{,}')}$.` };
  },
  stochq() {
    const a = pick([.2, .3, .4, .6, .7]); let b = pick([.1, .2, .5, .6, .9]); while (Math.abs(a + b - 1) < 1e-9) b = pick([.1, .2, .5, .9]);
    const ok = [[a, b], [1 - a, 1 - b]], row = [[a, 1 - a], [b, 1 - b]], neg = [[1.2, b], [-0.2, 1 - b]], off = [[a, b], [1 - a + 0.1, 1 - b]];
    const o = shuffle([ok, row, neg, off].map(M => '$' + pm(M.map(r => r.map(x => Math.round(x * 10) / 10))) + '$'));
    const ans = '$' + pm(ok.map(r => r.map(x => Math.round(x * 10) / 10))) + '$';
    return { t: 'mcq', q: 'Ma trận nào là <b>ma trận ngẫu nhiên</b> (theo quy ước của sách: phần tử không âm, mỗi <b>cột</b> cộng bằng 1)?', o, a: o.indexOf(ans), e: 'Kiểm tra từng cột: chỉ một ma trận có mọi phần tử không âm và tổng mỗi cột bằng 1.' };
  },
  steady() {
    const a = pick([.1, .2, .3, .4, .5]), b = pick([.1, .2, .3, .5, .6]), A = [[1 - a, b], [a, 1 - b]].map(r => r.map(x => Math.round(x * 10) / 10)), w = b / (a + b);
    return { t: 'num', q: `Tìm trạng thái dừng $w=(w_1,w_2)$ của $A=${pm(A)}$. Nhập $w_1$.`, _ans: [w], f: ['$w_1$'], hint: 'Nhập phân số hoặc số thập phân (sai số ±0,005).',
      check: v => near(v[0], w, 0.005), e: `$(A-I)v=0$ cho $v=(${fmt(b)},\\ ${fmt(a)})$; chia cho tổng: $w_1=\\dfrac{${fmt(b)}}{${fmt(a + b)}}\\approx${w.toFixed(3).replace('.', '{,}')}$.` };
  }
};
