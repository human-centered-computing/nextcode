let dictionary = {};
let current = null;
const language = document.getElementById('language');
const translate = key => dictionary[key] || key;
function field(list, label, value) {
  const term = document.createElement('dt'); term.textContent = translate(label);
  const detail = document.createElement('dd'); detail.textContent = value || '—';
  list.append(term, detail);
}
function render(data) {
  current = data;
  document.getElementById('chain').textContent = data.chain_id;
  document.getElementById('reachable').textContent = `${data.nodes.filter(node => node.available).length} / 4`;
  document.getElementById('applications').textContent = (data.ledger?.applications || []).map(app => app.name).join(' · ') || '—';
  document.getElementById('transactions').textContent = data.ledger?.receipt_count ?? '—';
  const target = document.getElementById('nodes'); target.replaceChildren();
  for (const node of data.nodes) {
    const card = document.createElement('article'); card.className = 'node';
    const heading = document.createElement('h2'); heading.textContent = `${translate('node')} ${node.index + 1}`;
    const badge = document.createElement('p'); badge.className = node.available ? 'badge' : 'offline';
    badge.textContent = translate(node.available ? 'online' : 'offline');
    const list = document.createElement('dl');
    field(list, 'height', node.status?.sync_info?.latest_block_height);
    field(list, 'hash', node.status?.sync_info?.latest_app_hash);
    field(list, 'sync', node.available ? translate(node.status?.sync_info?.catching_up ? 'syncing' : 'synced') : '—');
    card.append(heading, badge, list); target.append(card);
  }
  document.getElementById('updated').textContent = new Date().toLocaleTimeString(language.value);
}
async function loadLanguage(lang) {
  const dictionaries = await (await fetch('./i18n.json')).json();
  language.value = dictionaries[lang] ? lang : 'en'; dictionary = dictionaries[language.value];
  localStorage.setItem('nextledger.language', language.value);
  document.documentElement.lang = language.value; document.documentElement.dir = language.value === 'ar' ? 'rtl' : 'ltr';
  document.querySelectorAll('[data-i18n]').forEach(element => { element.textContent = translate(element.dataset.i18n); });
  document.getElementById('language-label').textContent = translate('language');
  if (current) render(current);
}
async function refresh() {
  try {
    const response = await fetch('./api/v1/network', { cache: 'no-store' });
    if (!response.ok) throw new Error('unavailable');
    render(await response.json()); document.getElementById('error').textContent = '';
  } catch { document.getElementById('error').textContent = translate('error'); }
}
async function init() {
  if (location.pathname.startsWith('/nextledger')) document.getElementById('portal').hidden = false;
  await loadLanguage(localStorage.getItem('nextledger.language') || 'en');
  language.onchange = () => loadLanguage(language.value);
  await refresh(); setInterval(refresh, 5000);
}
init();
