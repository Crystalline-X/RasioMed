'use strict';
const $ = (id) => document.getElementById(id);
const set = (id, value) => ($(id).textContent = value);
const num = (value, decimals = 0) =>
  value.toLocaleString('id-ID', {
    minimumFractionDigits: decimals,
    maximumFractionDigits: decimals,
  });
const paths = {
  chart: 'M4 20v-6m7 6V4m7 16V9',
  line: 'M3 18l6-7 4 4 8-10 M16 5h5v5',
  flask: 'M9 3h6M10 3v7L4.5 19a1.4 1.4 0 0 0 1.2 2h12.6a1.4 1.4 0 0 0 1.2-2L14 10V3M8 14h8',
  database: 'M4 6c0-4.6 16-4.6 16 0S4 10.6 4 6v12c0 4.6 16 4.6 16 0V6M4 12c0 4.6 16 4.6 16 0',
  code: 'M7 7l-5 5 5 5m10-10 5 5-5 5M14 4l-4 16',
  help: 'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M9.2 9a2.9 2.9 0 1 1 4.8 2.3c-1.4 1.1-2 1.2-2 2.7M12 17h.01',
  layers: 'M2 7l10-5 10 5-10 5z M2 12l10 5 10-5M2 17l10 5 10-5',
  play: 'M6 4.7Q6 2.9 7.7 4L20 11q1.6 1 0 2L7.7 20Q6 21 6 19z',
  down: 'M6 9l6 6 6-6',
  info: 'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M12 11v5M12 7.5h.01',
  loop: 'M16 2l3 3-3 3M19 5H8a5 5 0 0 0-5 5v3m5 9-3-3 3-3M5 19h11a5 5 0 0 0 5-5v-3',
  branch: 'M6 3v12m0 0a3 3 0 1 1 0 6 3 3 0 1 1 0-6m12-6a3 3 0 1 1 0-6 3 3 0 1 1 0 6m0 0q0 8-9 9',
  award: 'M7 3h10v6a5 5 0 0 1-10 0zM7 5H3v2q0 5 5 5m9-7h4v2q0 5-5 5m-4 2v3q0 3-4 3v1h8v-1q-4 0-4-3',
  check: 'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M7.5 12l3 3 6-6',
  arrow: 'M3 12h18m-7-7 7 7-7 7',
  download: 'M12 3v12m-5-5 5 5 5-5M3 15v4a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-4',
  left: 'M15 6l-6 6 6 6',
  right: 'M9 6l6 6-6 6',
  close: 'M6 6l12 12M6 18 18 6',
};
for (const el of document.querySelectorAll('[data-icon]')) {
  const icon = el.dataset.icon;
  el.innerHTML = `<svg aria-hidden="true" viewBox="0 0 24 24" stroke="currentColor" stroke-width="${icon === 'chart' ? 2.7 : 1.9}" stroke-linecap="round" stroke-linejoin="round" fill="${icon === 'play' ? 'currentColor' : 'none'}"><path d="${paths[icon]}"/></svg>`;
}

// Pilihan tetap di URL saat berpindah menu atau membuka ulang halaman.
const sourceID = new URLSearchParams(location.search).get('sumber') === 'sauryayan'
  ? 'sauryayan' : 'prasad22';
const isMain = sourceID === 'prasad22';
const unit = isMain ? 'catatan' : 'resep';
$('datasetChoice').value = sourceID;
$('datasetChoice').onchange = (event) => {
  const url = new URL(location.href);
  url.searchParams.set('sumber', event.target.value);
  location.assign(url);
};
let records = [],
  report,
  page = 0,
  simulationId = 0;
let bars = false,
  precision = 3;
const ms = (n) => num(n, precision);
const tabs = [...document.querySelectorAll('nav a')];
function navigate() {
  const current = tabs.find((a) => a.hash === location.hash) || tabs[0];
  for (const link of tabs) {
    if (link === current) link.setAttribute('aria-current', 'page');
    else link.removeAttribute('aria-current');
    $(link.hash.slice(1)).hidden = link !== current;
  }
  document.title = current.textContent + ' · RasioMed';
  window.scrollTo(0, 0);
  if (current.hash === '#perbandingan') draw();
}
window.addEventListener('hashchange', navigate);
const guide = document.querySelector('dialog');
document.querySelectorAll('[data-help]').forEach((el) => (el.onclick = () => guide.showModal()));
$('close').onclick = () => guide.close();

async function api(path) {
  const url = new URL('/api/' + path, location.href);
  url.searchParams.set('sumber', sourceID);
  const res = await fetch(url);
  const data = await res.json();
  if (!res.ok) throw new Error(data.pesan);
  return data;
}
function showError() {
  $('error').hidden = false;
  set(
    'error',
    'Tidak bisa mengakses server Python. Jalankan py app.py di folder proyek, lalu buka http://127.0.0.1:5050/ dan muat ulang.',
  );
}

function comparison({ iteratif: i, rekursif: r }) {
  return {
    name: i < r ? 'Iteratif' : i > r ? 'Rekursif' : 'Seri',
    diff: Math.abs(i - r),
    pct: (100 * Math.abs(i - r)) / Math.max(i, r),
  };
}
function renderReport() {
  const { titik, cocok, ronde } = report;
  const last = titik.at(-1);
  const { n, iteratif: i, rekursif: r } = last;
  const { name, diff, pct } = comparison(last);
  precision = n < 1000 ? 6 : 3;
  set('tested', num(n) + ' data');
  set('iter', ms(i));
  set('rec', ms(r));
  $('iterBar').style.width = (100 * i) / Math.max(i, r) + '%';
  $('recBar').style.width = (100 * r) / Math.max(i, r) + '%';
  $('outcome').classList.toggle('purple', r < i);
  set('winner', diff ? name + ' lebih cepat' : 'Waktu kedua metode sama');
  set(
    'explain',
    diff
      ? `Waktu eksekusi ${num(pct, 1)}% lebih singkat dibandingkan metode ${i < r ? 'rekursif' : 'iteratif'} pada ${num(n)} data.`
      : 'Kedua metode memerlukan waktu yang sama pada pengujian ini.',
  );
  set(
    'match',
    cocok === n
      ? `Hasil kedua metode cocok di ${num(n)} baris`
      : `${num(n - cocok)} pasang hasil berbeda`,
  );
  document.querySelector('.match i').hidden = cocok !== n;
  set(
    'details',
    [`Median ${ronde} putaran`, `${num(n)} ${unit}`,
      last.pasien === null ? 'Parameter simulasi' : `${num(last.pasien)} pasien`,
      `${num(last.pasangan)} pasangan angka berbeda`].join(' · '),
  );
  set(
    'method',
    `Python mengukur pencarian FPB dan pembagian kedua angka. Setelah pemanasan, urutan metode bergantian selama ${ronde} putaran. Pada setiap ukuran, satu putaran memproses setiap baris terpilih satu kali per metode. Grafik menampilkan median waktu. Pemuatan data dan validasi hasil berada di luar pengukuran.`,
  );
  $('results').innerHTML = titik
    .map((row) => {
      const c = comparison(row);
      return `<tr><td>${num(row.n)}</td><td>${ms(row.iteratif)}</td><td>${ms(row.rekursif)}</td><td>${ms(c.diff)}</td><td><span class="badge ${c.name === 'Rekursif' ? 'purple' : ''}">${c.name}</span></td></tr>`;
    })
    .join('');
  draw();
}

async function run() {
  $('error').hidden = true;
  $('size').disabled = $('run').disabled = $('export').disabled = true;
  $('run').lastElementChild.textContent = 'Menguji…';
  try {
    report = await api('uji?n=' + $('size').value);
    renderReport();
  } catch {
    showError();
    if (report) $('size').value = report.titik.at(-1).n;
  } finally {
    $('run').lastElementChild.textContent = 'Jalankan Uji';
    $('size').disabled = $('run').disabled = false;
    $('export').disabled = !report;
  }
}
$('run').onclick = run;
$('size').onchange = run;
$('export').onclick = () => {
  const data = [
    'Jumlah data,Iteratif (ms),Rekursif (ms),Selisih (ms),Lebih cepat,Putaran,Pasien berbeda,Pasangan angka berbeda,Baris tersedia,Sumber Kaggle,Asal dosis dan frekuensi',
  ];
  for (const row of report.titik) {
    const { name, diff } = comparison(row);
    data.push(
      [
        row.n,
        row.iteratif.toFixed(8),
        row.rekursif.toFixed(8),
        diff.toFixed(8),
        name,
        report.ronde,
        row.pasien,
        row.pasangan,
        report.sumber,
        $('sourceLink').href,
        isMain ? 'Simulasi RasioMed (seed 97)' : 'medications.csv',
      ].join(','),
    );
  }
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([data.join('\r\n')], { type: 'text/csv;charset=utf-8' }));
  a.download = 'RasioMed-' + sourceID + '-' + report.titik.at(-1).n + '.csv';
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1500);
};

function draw() {
  const plot = $('plot'),
    tip = $('tooltip');
  const w = plot.clientWidth,
    h = plot.clientHeight;
  if (!report || !w) return;
  tip.hidden = true;
  const rows = report.titik,
    compact = w < 540 || (w < 650 && rows.at(-1).n >= 100000);
  const left = precision === 6 ? 53 : compact ? 36 : 46,
    right = rows.at(-1).n >= 100000 ? 28 : 23;
  const top = 17,
    bottom = h - 28,
    step = (w - left - right) / (rows.length + (bars ? 0.5 : 0));
  const max = Math.max(...rows.flatMap((row) => [row.iteratif, row.rekursif]));
  const scale = 10 ** Math.floor(Math.log10(max / 5));
  const tick =
    [1, 1.25, 1.5, 2, 2.5, 3, 3.5, 4, 5, 6, 7, 8, 9, 10].find((t) => t * scale >= max / 5) * scale;
  const x = (k) => left + step * k,
    y = (v) => bottom - (v / (5 * tick)) * (bottom - top);
  let svg = '';
  for (let k = 0; k <= 5; k++) {
    const yp = y(k * tick);
    const text = (k * tick).toLocaleString('id-ID', { maximumFractionDigits: 6 });
    svg += `<line x1="${left}" x2="${w - right + (bars ? step * 0.5 : 0)}" y1="${yp}" y2="${yp}" stroke="#dce3eb" stroke-dasharray="${k ? '4 4' : 'none'}"/><text x="${left - 10}" y="${yp + 4}" text-anchor="end">${text}</text>`;
  }
  svg += `<text x="${left - 10}" y="3" text-anchor="end">ms</text>`;
  const interval = !compact ? 1 : step < 26 ? 5 : 2;
  for (let k = 0; k <= rows.length; k++) {
    if (k % interval) continue;
    const label = k ? num(rows[k - 1].n) : '0';
    svg += `<text x="${x(k)}" y="${bottom + 21}" text-anchor="middle">${label}</text>`;
  }
  for (const [key, color, dir] of [
    ['rekursif', '#8057e8', 1],
    ['iteratif', '#049b87', -1],
  ]) {
    const coords = rows.map((row, j) => [x(j + 1), y(row[key])]);
    if (bars) {
      const bw = Math.min(22, step * 0.35);
      for (const [xp, yp] of coords)
        svg += `<rect x="${xp + (dir === 1 ? 1 : -bw - 1)}" y="${yp}" rx="3" width="${bw}" height="${bottom - yp}" fill="${color}"/>`;
    } else {
      const d = 'M' + coords.map((p) => p.join(' ')).join(' L');
      svg += `<defs><linearGradient id="${key}" x2="0" y2="1"><stop stop-color="${color}" stop-opacity=".115"/><stop offset="1" stop-color="${color}" stop-opacity=".008"/></linearGradient></defs>
      <path d="${d} L${x(10)} ${bottom} H${x(1)} Z" fill="url(#${key})"/>
      <path d="${d}" fill="none" stroke="${color}" stroke-width="2.8" stroke-linejoin="round"/>`;
      for (const [xp, yp] of coords)
        svg += `<circle cx="${xp}" cy="${yp}" r="${compact ? 3 : 4}" stroke="${color}" stroke-width="2.2" fill="white"/>`;
    }
  }
  $('graph').innerHTML = svg;
  plot.onpointermove = plot.onpointerdown = (event) => {
    const pos = event.clientX - plot.getBoundingClientRect().left;
    const index = Math.min(10, Math.max(1, Math.round((pos - left) / step)));
    const row = rows[index - 1];
    tip.innerHTML = `<strong>${num(row.n)} data</strong><br><b></b>Iteratif ${ms(row.iteratif)} ms<br><b class="purple"></b>Rekursif ${ms(row.rekursif)} ms`;
    tip.hidden = false;
    tip.style.left =
      Math.max(
        0,
        Math.min(w - tip.offsetWidth, x(index) + (x(index) > w / 2 ? -tip.offsetWidth - 12 : 12)),
      ) + 'px';
    tip.style.top = Math.max(0, Math.min(h - tip.offsetHeight, y(row.rekursif) - 40)) + 'px';
  };
  plot.onpointerleave = (e) => {
    if (e.pointerType !== 'touch') tip.hidden = true;
  };
}
document.addEventListener('pointerdown', (e) => {
  if (!$('plot').contains(e.target)) $('tooltip').hidden = true;
});
new ResizeObserver(draw).observe($('plot'));
for (const id of ['bar', 'line'])
  $(id).onclick = () => {
    bars = id === 'bar';
    $('line').setAttribute('aria-pressed', String(!bars));
    $('bar').setAttribute('aria-pressed', String(bars));
    draw();
  };

function renderSimTimes({ waktu_ns, ronde, ulangan }) {
  const { iteratif: i, rekursif: r } = waktu_ns;
  const { name, diff } = comparison(waktu_ns);
  const max = Math.max(i, r, 1);
  set('simIter', num(i) + ' ns');
  set('simRec', num(r) + ' ns');
  $('simIterBar').style.width = (100 * i) / max + '%';
  $('simRecBar').style.width = (100 * r) / max + '%';
  $('simAward').hidden = !diff;
  $('simOutcome').classList.toggle('purple', r < i);
  set('simWinner', diff ? name + ' lebih cepat' : 'Waktu kedua metode sama');
  set('simDiff', diff ? 'Selisih ' + num(diff) + ' ns per perhitungan' : 'Setelah pembulatan ke nanodetik');
  set(
    'simMethod',
    `Estimasi per penyederhanaan dalam nanodetik (ns). Median ${ronde} putaran, masing-masing ${num(ulangan)} kali untuk pasangan ini. Hasil dapat berubah saat diuji ulang.`,
  );
}

let simTimer;
const simSections = ['ratio', 'steps', 'formula', 'simBench'];
function simulate(delay = 0) {
  clearTimeout(simTimer);
  const id = ++simulationId;
  const a = $('dose').valueAsNumber,
    b = $('freq').valueAsNumber;
  const valid = $('dose').checkValidity() && $('freq').checkValidity();
  $('validation').hidden = valid;
  for (const key of simSections) $(key).hidden = true;
  if (!valid) return;
  if (delay) simTimer = setTimeout(() => loadSimulation(a, b, id), delay);
  else loadSimulation(a, b, id);
}

async function loadSimulation(a, b, id) {
  $('simRepeat').disabled = true;
  try {
    const data = await api(`simulasi?a=${a}&b=${b}`);
    if (id !== simulationId) return;
    const { hasil: [f, d, j], langkah } = data;
    renderSimTimes(data);
    $('error').hidden = true;
    set('raw', num(a) + ' : ' + num(b));
    set('gcd', num(f));
    set('simple', num(d) + ' : ' + num(j));
    set(
      'formula',
      `Bagi kedua angka dengan ${num(f)}. Hasilnya ${num(a)} ÷ ${num(f)} = ${num(d)} dan ${num(b)} ÷ ${num(f)} = ${num(j)}.`,
    );
    set('iterCount', langkah.length + ' iterasi');
    set('recCount', langkah.length + 1 + ' panggilan');
    $('iterSteps').innerHTML = langkah
      .map(([x, y, r]) => `<li>${num(x)} ÷ ${num(y)} bersisa ${num(r)}</li>`)
      .join('');
    set('iterResult', 'FPB = ' + num(f));
    $('recSteps').innerHTML =
      langkah.map(([x, y]) => `<li>fpb(${num(x)}, ${num(y)})</li>`).join('') +
      `<li>fpb(${num(f)}, 0) = ${num(f)}</li>`;
    for (const key of simSections) $(key).hidden = false;
  } catch {
    if (id !== simulationId) return;
    $('simBench').hidden = true;
    showError();
  } finally {
    if (id === simulationId) $('simRepeat').disabled = false;
  }
}
$('simRepeat').onclick = () => {
  set('simWinner', 'Mengukur ulang…');
  set('simDiff', '');
  $('simAward').hidden = true;
  loadSimulation($('dose').valueAsNumber, $('freq').valueAsNumber, ++simulationId);
};
function choose(index) {
  $('sample').value = index;
  if (index !== '') {
    const r = records[index];
    set(
      'schedule',
      isMain
        ? `Simulasi selama ${r.hari} hari rawat · ${num(r.mg_harian)} mg/hari × ${r.hari} = ${num(r.dosis)} mg · ${r.per_hari} kali/hari × ${r.hari} = ${r.jumlah} kali`
        : `Jadwal resep sintetis · ${num(Number(r.per_dosis), Number.isInteger(Number(r.per_dosis)) ? 0 : 2)} mg per pemberian × ${r.per_hari} kali sehari × ${r.hari} hari`,
    );
    $('schedule').hidden = false;
    $('dose').value = records[index].dosis;
    $('freq').value = records[index].jumlah;
  } else {
    $('schedule').hidden = true;
    $('dose').focus();
  }
  simulate();
}
$('sample').onchange = (e) => choose(e.target.value);
$('dose').oninput = $('freq').oninput = () => {
  $('schedule').hidden = true;
  $('sample').value = '';
  simulate(220);
};

let requestNo = 0,
  searchTimer;
async function listRecords() {
  const serial = ++requestNo;
  const start = page * 10;
  $('prev').disabled = $('next').disabled = true;
  let response;
  try {
    response = await api(`resep?q=${encodeURIComponent($('search').value.trim())}&page=${page}`);
  } catch {
    if (serial === requestNo) showError();
    return;
  }
  if (serial !== requestNo) return;
  const { total, data } = response;
  const end = start + data.length;
  $('records').replaceChildren();
  for (const row of data) {
    const tr = $('records').insertRow(),
      [f, d, j] = row.hasil;
    for (const v of [
      row.id,
      row.obat,
      row.hari + ' hari',
      num(row.dosis),
      num(row.jumlah),
      num(f),
      num(d) + ' : ' + num(j),
    ]) {
      tr.insertCell().textContent = v;
    }
    const btn = document.createElement('button');
    btn.className = 'link';
    btn.textContent = 'Simulasi →';
    btn.onclick = () => {
      let index = records.findIndex((r) => r.id === row.id);
      if (index < 0) {
        index = records.length;
        records.push(row);
        $('sample').add(new Option(row.id + ' · ' + row.obat, index));
      }
      choose(index);
      location.hash = 'simulasi';
    };
    tr.insertCell().append(btn);
  }
  if (!total) {
    const cell = $('records').insertRow().insertCell();
    cell.colSpan = 8;
    cell.textContent = 'Tidak ada ID atau obat yang cocok.';
  }
  set('range', total ? `${num(start + 1)}–${num(end)} dari ${num(total)} ${unit}` : `0 ${unit}`);
  $('prev').disabled = page === 0;
  $('next').disabled = end >= total;
}
$('search').oninput = () => {
  page = 0;
  requestNo++;
  $('prev').disabled = $('next').disabled = true;
  clearTimeout(searchTimer);
  searchTimer = setTimeout(listRecords, 180);
};
$('prev').onclick = () => {
  page--;
  listRecords();
};
$('next').onclick = () => {
  page++;
  listRecords();
};

function showSource(meta) {
  const count = num(isMain ? meta.catatan : meta.resep);
  const author = isMain ? 'Prasad Patil' : 'Sauryayan Ralhi';
  $('kaggle').href = $('sourceLink').href = meta.sumber;
  set('kaggle', `Healthcare Dataset · ${author} · Versi 2 ↗`);
  $('datasetChoice').disabled = false;
  if (isMain) {
    set('context', 'Data Kaggle memuat nama obat dan tanggal rawat. Dosis dan frekuensi hanya disimulasikan untuk latihan FPB.');
    set('source', `Dari ${num(meta.mentah)} catatan rawat inap sintetis, ${num(meta.duplikat)} baris duplikat disisihkan. Tersisa ${count} catatan dengan ${num(meta.pasangan)} pasangan angka uji berbeda.`);
    set('recordNote', 'ID HC mengikuti urutan baris di healthcare_dataset.csv. Lama rawat dihitung dari tanggal keluar dikurangi tanggal masuk. Pilih Simulasi untuk melihat perhitungan angka uji.');
    set('analysisInputs', 'Selama simulasi, a = total mg per hari × lama rawat dan b = jumlah pemberian per hari × lama rawat. Kedua nilai harian dibuat untuk pengujian. Faktor lama rawat akan habis saat rasio disederhanakan.');
    set('guideData', `Topik 97 memakai ${count} catatan berbeda dari prasad22. CSV tidak memuat dosis atau frekuensi. RasioMed membuat dua angka uji per baris, 1–1.000 mg per hari dan 1–4 kali per hari, dengan seed ${meta.seed} agar nilainya tetap. Lama rawat menjadi durasi simulasi. Angka ini hanya untuk latihan algoritma.`);
  } else {
    set('context', 'Dataset pembanding memakai dosis, frekuensi, dan durasi dari resep sintetis di medications.csv.');
    set('source', `${count} resep dari ${num(meta.pasien)} pasien sintetis, disaring dari ${num(meta.mentah)} baris medications.csv.`);
    set('recordTitle', 'Data resep');
    set('recordID', 'ID resep');
    set('duration', 'Durasi');
    set('doseColumn', 'Total (mg)');
    set('freqColumn', 'Pemberian (kali)');
    set('recordNote', 'ID RX mengikuti urutan baris di medications.csv. Jumlah pemberian = frekuensi harian × durasi. Total mg = dosis per pemberian × jumlah pemberian.');
    set('analysisInputs', 'Pada dataset pembanding, b = jumlah pemberian per hari × durasi resep dan a = mg per pemberian × b.');
    set('guideData', `Tersedia ${count} resep sintetis dari Kaggle. Aplikasi mengambil N resep berbeda, dengan satu resep per pasien untuk ${num(meta.pasien)} baris pertama. Beberapa resep memiliki angka yang sama.`);
  }
}

async function init() {
  navigate();
  try {
    const { data, kode, ukuran, meta } = await api('info');
    records = data;
    showSource(meta);
    $('sample').replaceChildren();
    $('size').replaceChildren(...ukuran.map((n) => new Option(num(n) + ' data', n, false, n === 50000)));
    $('sample').add(new Option('Input manual', ''));
    records.forEach((r, i) => $('sample').add(new Option(r.id + ' · ' + r.obat, i)));
    kode.forEach((code, i) => set('code' + i, code.trim()));
    listRecords();
    choose(0);
    await run();
  } catch {
    showError();
    set('winner', 'Server tidak tersedia');
    set('explain', 'Buka proyek melalui server Python.');
    set('details', 'Data belum tersedia.');
    set('match', 'Pengujian belum berjalan.');
  }
}
init();
