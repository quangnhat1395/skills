{
// Engine lộ trình học (dùng chung). Cần: helpers.js, KaTeX + auto-render, COURSE, IMGS, CAPS, (tùy chọn) GEN.
const $ = id => document.getElementById(id);
const META = COURSE.meta || {}, UNITS = COURSE.units || [];
const G = typeof GEN !== 'undefined' ? GEN : {};
document.title = META.title || document.title;
$('ttl').textContent = META.title || '';
$('sub').innerHTML = META.subtitle || '';
$('credit').innerHTML = (META.credit ? META.credit + ' ' : '') + 'Tiến độ chỉ lưu trên trình duyệt này — dùng “Chuyển tiến độ” để mang sang máy khác.';
if (META.brand) document.documentElement.style.setProperty('--brand', META.brand);
// ---------- trạng thái người học ----------
const KEY = META.key || ('lotrinh-' + (META.title || 'course'));
const FIG = META.figLabel || 'Hình từ sách';
let S = { done: {}, xp: 0, days: {}, streak: 0, last: '', wrong: [] };
try { const raw = localStorage.getItem(KEY); if (raw) S = Object.assign(S, JSON.parse(raw)); } catch (e) {}
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} };
const ORDER = []; UNITS.forEach((u, ui) => u.lessons.forEach((l, li) => ORDER.push(ui + '.' + li)));
const isDone = id => (S.done[id] || 0) > 0;
const unlocked = id => { const i = ORDER.indexOf(id); return i === 0 || isDone(ORDER[i - 1]) || isDone(id); };
const GOAL = 30;
const addXP = n => {
  const t = today(); S.xp += n; S.days[t] = (S.days[t] || 0) + n;
  if (S.last !== t) { const y = new Date(); y.setDate(y.getDate() - 1); const ys = y.getFullYear() + '-' + String(y.getMonth() + 1).padStart(2, '0') + '-' + String(y.getDate()).padStart(2, '0'); S.streak = S.last === ys ? S.streak + 1 : 1; S.last = t; }
  save();
};

// ---------- trang lộ trình ----------
function renderHome() {
  const t = today(), dx = S.days[t] || 0, st = S.last === t ? S.streak : (S.streak && (() => { const y = new Date(); y.setDate(y.getDate() - 1); return S.last === y.getFullYear() + '-' + String(y.getMonth() + 1).padStart(2, '0') + '-' + String(y.getDate()).padStart(2, '0'); })() ? S.streak : 0);
  const doneN = ORDER.filter(isDone).length;
  $('stats').innerHTML = `<div class="stat"><b>${st}</b><span>ngày liên tiếp</span></div><div class="stat"><b>${S.xp}</b><span>XP</span></div><div class="stat"><b>${doneN}/${ORDER.length}</b><span>bài đã học</span></div><div class="stat"><b>${Math.min(dx, GOAL)}/${GOAL}</b><span>mục tiêu hôm nay</span><div class="goal"><i style="width:${Math.min(100, dx / GOAL * 100)}%"></i></div></div>`;
  $('tools').innerHTML = `<button class="btn pri" id="review" ${S.wrong.length ? '' : 'disabled'}>Ôn lỗi sai${S.wrong.length ? ' (' + S.wrong.length + ')' : ''}</button><button class="btn" id="xfer">Chuyển tiến độ</button>`;
  const cur = ORDER.find(id => !isDone(id) && unlocked(id));
  $('path').innerHTML = UNITS.map((u, ui) => `<section class="unit" style="--uc:${u.color}">
    <div class="uh" style="background:${u.color}"><div><h2>${ui + 1}. ${esc(u.title)}</h2><p>${esc(u.sub)}</p></div><button class="btn" data-test="${ui}">Kiểm tra vượt cấp</button></div>
    <div class="nodes">${u.lessons.map((l, li) => { const id = ui + '.' + li, ok = unlocked(id), n = Math.min(3, S.done[id] || 0), off = Math.sin((li + ui) * 1.3).toFixed(2);
      return `<button class="node ${id === cur ? 'cur' : ''}" data-l="${id}" ${ok ? '' : 'disabled'} style="--o:${off}" aria-label="${esc(l.title)}"><span class="dot" style="background:${u.color}">${isDone(id) ? '✓' : li + 1}</span><span class="nm">${esc(l.title)}</span><span class="lv">${[0, 1, 2].map(k => `<i class="${k < n ? 'on' : ''}"></i>`).join('')}</span></button>`; }).join('')}</div></section>`).join('');
}

// ---------- phiên học ----------
let P = null; // {kind, ui, li, queue, i, hearts, total, done, cur, firstTry, ans, locked, wrongIds}
const mk = (spec, id) => { const it = spec.t === 'gen' ? (G[spec.g] ? G[spec.g]() : { t: 'tf', q: 'Thiếu bộ sinh bài: ' + esc(spec.g), a: true, e: '' }) : Object.assign({}, spec); it.id = id; it.spec = spec; return it; };
function start(kind, ui, li) {
  let q = [];
  if (kind === 'lesson') {
    const L = UNITS[ui].lessons[li];
    L.cards.forEach(c => q.push({ t: 'card', c }));
    q.push({ t: 'ex', c: L.example });
    shuffle(L.items.map((s, k) => [s, k])).forEach(([s, k]) => q.push(mk(s, ui + '.' + li + '.' + k)));
  } else if (kind === 'test') {
    const pool = []; UNITS[ui].lessons.forEach((L, li2) => L.items.forEach((s, k) => pool.push([s, ui + '.' + li2 + '.' + k])));
    shuffle(pool).slice(0, 8).forEach(([s, id]) => q.push(mk(s, id)));
  } else {
    shuffle(S.wrong).slice(0, 8).forEach(id => { const [a, b, c] = id.split('.').map(Number); const s = UNITS[a] && UNITS[a].lessons[b] && UNITS[a].lessons[b].items[c]; if (s) q.push(mk(s, id)); });
  }
  P = { kind, ui, li, queue: q, i: 0, hearts: 3, total: q.length, correct: 0, missed: new Set() };
  document.documentElement.style.setProperty('--uc', UNITS[ui] ? UNITS[ui].color : '#2448d8');
  $('play').classList.add('on'); document.body.style.overflow = 'hidden';
  show();
}
function quit() { $('play').classList.remove('on'); document.body.style.overflow = ''; P = null; renderHome(); }
function bar() { $('pg').style.width = Math.round(P.i / P.total * 100) + '%'; $('hp').textContent = '♥ ' + P.hearts; $('hp').style.visibility = P.queue[P.i] && /card|ex/.test(P.queue[P.i].t) ? 'hidden' : 'visible'; }
function setFB(state, html, label) { $('go').disabled = false; const fb = $('fb'); fb.className = 'fb' + (state ? ' ' + state : ''); $('msg').innerHTML = html || ''; $('go').textContent = label; math($('msg')); }
function show() {
  if (P.i >= P.queue.length) return finish(true);
  bar(); const it = P.queue[P.i], st = $('stage'); P.cur = it; P.answered = false; P.ans = null;
  if (it.t === 'card') {
    const c = it.c;
    st.innerHTML = `<div class="kind">Lý thuyết</div><h3>${c.h}</h3><div class="body">${c.b}</div>${c.img && IMGS[c.img] ? `<figure class="fig"><img alt="${esc(FIG)}" src="${IMGS[c.img]}"><figcaption>${CAPS[c.img] ? CAPS[c.img] + ' — ' : ''}${esc(FIG)}${c.src ? ', ' + esc(c.src) : ''}</figcaption></figure>` : `<p class="src">Nguồn: ${esc(c.src)}</p>`}`;
    setFB('', '', 'Tiếp tục'); P.answered = true;
  } else if (it.t === 'ex') {
    const c = it.c; P.step = 0;
    st.innerHTML = `<div class="kind">Ví dụ</div><h3>${c.h}</h3><div class="body">${c.q}</div><div class="steps" id="steps"></div>`;
    setFB('', 'Bấm để xem từng bước giải.', 'Bước tiếp theo');
  } else {
    st.innerHTML = `<div class="kind">Luyện tập</div><div class="q">${it.q}</div><div id="w"></div>`;
    ({ mcq: uiMCQ, tf: uiTF, match: uiMatch, order: uiOrder, num: uiNum })[it.t](it, $('w'));
    setFB('', '', 'Kiểm tra'); $('go').disabled = it.t !== 'num';
  }
  math(st); st.parentElement.scrollTop = 0;
}
function uiMCQ(it, w) {
  w.innerHTML = `<div class="opts">${it.o.map((o, k) => `<button class="opt" data-k="${k}">${o}</button>`).join('')}</div>`;
  w.querySelectorAll('.opt').forEach(b => b.onclick = () => { if (P.answered) return; w.querySelectorAll('.opt').forEach(x => x.classList.remove('sel')); b.classList.add('sel'); P.ans = +b.dataset.k; $('go').disabled = false; });
}
function uiTF(it, w) { it.o = ['Đúng', 'Sai']; it.a = it.a ? 0 : 1; uiMCQ(it, w); }
const PAIR = ['#2448d8', '#d4391f', '#0f8b8d', '#b5179e', '#e07a00', '#1d7a3f'];
function uiMatch(it, w) {
  const L = shuffle(it.p.map((p, k) => [p[0], k])), R = shuffle(it.p.map((p, k) => [p[1], k])); let sel = null, left = it.p.length; it.miss = false;
  w.innerHTML = `<div class="mcols"><div class="opts">${L.map(([t, k]) => `<button class="opt" data-s="L" data-k="${k}">${t}</button>`).join('')}</div><div class="opts">${R.map(([t, k]) => `<button class="opt" data-s="R" data-k="${k}">${t}</button>`).join('')}</div></div><p class="hint">Chọn một ô bên trái rồi một ô bên phải.</p>`;
  w.querySelectorAll('.opt').forEach(b => b.onclick = () => {
    if (b.disabled) return;
    if (!sel || sel.dataset.s === b.dataset.s) { w.querySelectorAll('.opt').forEach(x => x.classList.remove('sel')); sel = b; b.classList.add('sel'); return; }
    if (sel.dataset.k === b.dataset.k) { const n = it.p.length - left, pc = PAIR[n % PAIR.length]; [sel, b].forEach(x => { x.classList.remove('sel'); x.classList.add('pair'); x.style.setProperty('--pc', pc); x.insertAdjacentHTML('afterbegin', `<span class="pn">${n + 1}</span>`); x.disabled = true; }); left--; if (!left) { P.ans = !it.miss; $('go').disabled = false; } }
    else { it.miss = true; const s0 = sel; [s0, b].forEach(x => x.classList.add('no')); setTimeout(() => [s0, b].forEach(x => x.classList.remove('no', 'sel')), 450); }
    sel = null;
  });
}
function uiOrder(it, w) {
  const bank = shuffle(it.s.map((t, k) => [t, k])); const picked = [];
  const draw = () => {
    w.innerHTML = `<div class="ans" id="ans">${picked.map(k => `<button class="chip" data-k="${k}">${it.s[k]}</button>`).join('') || '<span class="hint">Chạm các bước bên dưới theo đúng thứ tự.</span>'}</div><div class="bank">${bank.filter(([, k]) => !picked.includes(k)).map(([t, k]) => `<button class="chip" data-k="${k}">${t}</button>`).join('')}</div>`;
    math(w);
    w.querySelectorAll('.chip').forEach(c => c.onclick = () => { if (P.answered) return; const k = +c.dataset.k; const i = picked.indexOf(k); if (i >= 0) picked.splice(i, 1); else picked.push(k); P.ans = picked.length === it.s.length ? picked.slice() : null; $('go').disabled = !P.ans; draw(); });
  };
  draw();
}
function uiNum(it, w) {
  w.innerHTML = `<div class="fields">${it.f.map((f, k) => `<label>${f}<input id="f${k}" inputmode="decimal" autocomplete="off"></label>`).join('')}</div>${it.hint ? `<p class="hint">${it.hint}</p>` : ''}`;
  w.querySelectorAll('input').forEach(x => x.onkeydown = e => { if (e.key === 'Enter') $('go').click(); });
}
function grade(it) {
  if (it.t === 'mcq' || it.t === 'tf') return P.ans === it.a;
  if (it.t === 'match') return P.ans === true;
  if (it.t === 'order') return P.ans.every((k, i) => k === i);
  if (it.t === 'num') { const v = it.f.map((_, k) => num($('f' + k).value)); if (v.some(isNaN)) return null; return it.check(v); }
}
function go() {
  if (!P) return;
  const it = P.cur;
  if (it.t === 'ex' && !P.answered) {
    const s = it.c.steps; const box = $('steps'); const d = document.createElement('div'); d.className = 'step'; d.innerHTML = s[P.step]; box.appendChild(d); math(d); P.step++;
    if (P.step >= s.length) { P.answered = true; setFB('', '', 'Tiếp tục'); }
    return;
  }
  if (P.answered) { P.i++; return show(); }
  const r = grade(it);
  if (r === null) { setFB('', 'Hãy nhập đủ các ô bằng số (ví dụ −2, 3/4, 0,25, √2).', 'Kiểm tra'); return; }
  P.answered = true;
  if (it.t === 'mcq' || it.t === 'tf') $('w').querySelectorAll('.opt').forEach((b, k) => { b.disabled = true; if (k === it.a) b.classList.add('ok'); else if (k === P.ans) b.classList.add('no'); });
  if (it.t === 'order' && !r) $('ans').insertAdjacentHTML('afterend', `<div class="steps">${it.s.map((t, k) => `<div class="step">${k + 1}. ${t}</div>`).join('')}</div>`), math($('w'));
  const id = it.id;
  if (r) {
    if (!P.missed.has(id)) P.correct++;
    if (P.kind === 'review' || !P.missed.has(id)) { const j = S.wrong.indexOf(id); if (j >= 0 && P.kind === 'review') S.wrong.splice(j, 1); }
    setFB('ok', `<b>Chính xác!</b>${it.e || ''}`, 'Tiếp tục');
  } else {
    P.hearts--; P.missed.add(id); if (!S.wrong.includes(id)) S.wrong.push(id);
    P.queue.push(mk(it.spec, id)); P.total++;
    setFB('no', `<b>Chưa đúng.</b>${it.e || ''}`, P.hearts > 0 ? 'Tiếp tục' : 'Xem kết quả');
    if (P.hearts <= 0) { save(); P.answered = 'dead'; }
  }
  save(); bar();
}
function finish(ok) {
  $('pg').style.width = '100%';
  const st = $('stage');
  if (!ok) {
    st.innerHTML = `<div class="end"><div class="big">0 ♥</div><h3>Hết tim rồi</h3><p>Không sao — xem lại thẻ lý thuyết rồi thử lại nhé. Các câu sai đã được thêm vào “Ôn lỗi sai”.</p></div>`;
    setFB('', '', 'Về lộ trình'); P.answered = 'end'; return;
  }
  let msg = '';
  if (P.kind === 'lesson') { const id = P.ui + '.' + P.li; S.done[id] = (S.done[id] || 0) + 1; const xp = 10 + P.correct; addXP(xp); msg = `+${xp} XP`; }
  else if (P.kind === 'test') { ORDER.forEach(id => { if (+id.split('.')[0] <= P.ui && !isDone(id)) S.done[id] = 1; }); addXP(20); msg = 'Đã mở khóa tới hết chương này · +20 XP'; }
  else { addXP(5 + P.correct); msg = `+${5 + P.correct} XP`; }
  save();
  st.innerHTML = `<div class="end"><div class="big">${msg}</div><h3>${P.kind === 'test' ? 'Vượt cấp thành công!' : 'Hoàn thành!'}</h3><p>Đúng ngay lần đầu: ${P.correct} câu · còn ${P.hearts} ♥</p></div>`;
  setFB('ok', '', 'Về lộ trình'); P.answered = 'end'; math(st);
}
$('go').onclick = () => { if (P && P.answered === 'end') return quit(); if (P && P.answered === 'dead') return finish(false); go(); };
$('quit').onclick = quit;
document.addEventListener('keydown', e => { if (e.key === 'Escape' && P) quit(); });

// ---------- chuyển tiến độ ----------
function xfer() {
  const code = btoa(unescape(encodeURIComponent(JSON.stringify(S))));
  $('box').innerHTML = `<h3>Chuyển tiến độ</h3><p>Sao chép mã này và dán ở máy khác để tiếp tục học.</p><textarea id="code" readonly>${esc(code)}</textarea><div class="row"><button class="btn pri" id="cp">Sao chép</button></div><p style="margin-top:18px">Dán mã từ máy khác:</p><textarea id="inp" placeholder="Dán mã tiến độ vào đây"></textarea><div class="row"><button class="btn pri" id="ld">Nạp tiến độ</button><button class="btn" id="cl">Đóng</button></div><p class="hint" id="xm"></p>`;
  $('modal').classList.add('on');
  $('cp').onclick = () => { const t = $('code'); t.select(); (navigator.clipboard ? navigator.clipboard.writeText(code) : Promise.reject()).then(() => $('xm').textContent = 'Đã sao chép.', () => $('xm').textContent = 'Hãy chọn và sao chép thủ công.'); };
  $('ld').onclick = () => { try { const o = JSON.parse(decodeURIComponent(escape(atob($('inp').value.trim())))); if (!o || typeof o.done !== 'object') throw 0; S = Object.assign({ done: {}, xp: 0, days: {}, streak: 0, last: '', wrong: [] }, o); save(); $('modal').classList.remove('on'); renderHome(); } catch (e) { $('xm').textContent = 'Mã không hợp lệ.'; } };
  $('cl').onclick = () => $('modal').classList.remove('on');
}
$('modal').onclick = e => { if (e.target.id === 'modal') $('modal').classList.remove('on'); };

// ---------- sự kiện trang chủ ----------
document.addEventListener('click', e => {
  const n = e.target.closest('[data-l]'); if (n && !n.disabled) { const [u, l] = n.dataset.l.split('.').map(Number); return start('lesson', u, l); }
  const t = e.target.closest('[data-test]'); if (t) return start('test', +t.dataset.test);
  if (e.target.id === 'review') return start('review', -1);
  if (e.target.id === 'xfer') return xfer();
});
renderHome();
window.__GEN = G; window.__num = num;
}
