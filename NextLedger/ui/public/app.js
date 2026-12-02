const BASE_PATH = window.location.pathname.startsWith('/nextledger') ? '/nextledger' : '';

const I18N = {
  tr: {
    mode: 'YEREL BLOK ZİNCİRİ PİLOTU',
    subtitle: 'Kayıt bütünlüğü, düğümler arasında ortak. Dört doğrulayıcı, ayrı anahtarlar ve yerel veri alanları.',
    btnRefresh: 'Yenile',
    disclosureLabel: 'PİLOT BİLDİRİMİ',
    disclosure: 'Sentetik yerel ağ. Dört düğüm aynı bilgisayarda çalışır; kurumsal bağımsızlık ve üretime hazır olma doğrulanmamıştır. Makbuz bütünlüğü kaydeder; kaynak doğruluğunu veya insani faydayı kanıtlamaz.',
    tabValidators: 'Ağ ve Doğrulayıcılar',
    tabApps: 'Kayıtlı Uygulamalar ve İşlemler',
    tabGov: 'Yönetişim ve Bütünlük İlkeleri',
    validatorsTitle: 'Doğrulayıcı Düğümler (CometBFT BFT Kümesi)',
    refreshLabel: 'Son güncelleme:',
    autoRefresh: 'Her 5 saniyede otomatik yenilenir',
    appsTitle: 'Kayıtlı Kaynak Uygulamalar ve Zincir İşlemleri',
    appsHint: 'NextLedger ağına kanıt özeti (anchor) yazma yetkisi olan uygulamalar ve işlenen toplam işlem sayısı.',
    govTitle: 'NextLedger Yönetişim ve Bütünlük İlkeleri',
    signIn: 'NextID ile Giriş Yap',
    signOut: 'Çıkış Yap',
    navDashboard: 'Dashboard',
    portalHome: 'NextLife Portal',
    node: 'Doğrulayıcı',
    online: 'Çevrimiçi',
    offline: 'Erişilemiyor',
    synced: 'Eşitlendi',
    syncing: 'Yakalanıyor',
    height: 'Blok Yüksekliği',
    version: 'CometBFT Sürümü',
    blockTime: 'Son Blok Zamanı',
    moniker: 'Düğüm Adı',
    hash: 'Uygulama Özeti (App Hash)',
    errorNet: 'NextLedger ağ durumuna şu an erişilemiyor.'
  },
  en: {
    mode: 'LOCAL BLOCKCHAIN PILOT',
    subtitle: 'Evidence integrity, shared across nodes. Four validators, separate keys and local state.',
    btnRefresh: 'Refresh',
    disclosureLabel: 'PILOT DISCLOSURE',
    disclosure: 'Synthetic local network. All four nodes run on one host; institutional independence and production readiness are not established. A receipt records integrity, not source truth or human benefit.',
    tabValidators: 'Network & Validators',
    tabApps: 'Registered Applications & Receipts',
    tabGov: 'Governance & Integrity Principles',
    validatorsTitle: 'Validator Nodes (CometBFT BFT Cluster)',
    refreshLabel: 'Last updated:',
    autoRefresh: 'Auto-refreshes every 5 seconds',
    appsTitle: 'Registered Source Applications & Anchored Receipts',
    appsHint: 'Applications registered to anchor integrity digests into NextLedger and total committed transactions.',
    govTitle: 'NextLedger Governance & Integrity Principles',
    signIn: 'Sign in with NextID',
    signOut: 'Sign Out',
    navDashboard: 'Dashboard',
    portalHome: 'NextLife Portal',
    node: 'Validator',
    online: 'Online',
    offline: 'Unavailable',
    synced: 'Synchronized',
    syncing: 'Catching up',
    height: 'Block Height',
    version: 'CometBFT Version',
    blockTime: 'Latest Block Time',
    moniker: 'Node Moniker',
    hash: 'App Hash',
    errorNet: 'Network status unavailable.'
  },
  de: {
    mode: 'LOKALER BLOCKCHAIN-PILOT',
    subtitle: 'Nachweisintegrität über mehrere Knoten. Vier Validatoren, getrennte Schlüssel und lokale Daten.',
    btnRefresh: 'Aktualisieren',
    disclosureLabel: 'PILOT-HINWEIS',
    disclosure: 'Synthetisches lokales Netz. Alle vier Knoten laufen auf einem Host; institutionelle Unabhängigkeit und Produktionsreife sind nicht nachgewiesen.',
    tabValidators: 'Netzwerk & Validatoren',
    tabApps: 'Registrierte Anwendungen & Belege',
    tabGov: 'Governance & Integrität',
    validatorsTitle: 'Validator-Knoten (CometBFT BFT)',
    refreshLabel: 'Aktualisiert:',
    autoRefresh: 'Automatische Aktualisierung alle 5 Sek.',
    appsTitle: 'Registrierte Quellanwendungen & Transaktionen',
    appsHint: 'Registrierte Anwendungen und insgesamt verankerte Belege.',
    govTitle: 'NextLedger Governance-Grundsätze',
    signIn: 'Mit NextID anmelden',
    signOut: 'Abmelden',
    navDashboard: 'Dashboard',
    portalHome: 'NextLife Portal',
    node: 'Validator',
    online: 'Online',
    offline: 'Nicht erreichbar',
    synced: 'Synchronisiert',
    syncing: 'Holt auf',
    height: 'Blockhöhe',
    version: 'CometBFT-Version',
    blockTime: 'Letzte Blockzeit',
    moniker: 'Knotenname',
    hash: 'App-Hash',
    errorNet: 'Netzwerkstatus nicht verfügbar.'
  },
  ar: {
    mode: 'شبكة بلوك تشين محلية تجريبية',
    subtitle: 'سلامة الأدلة عبر عدة عقد. أربع عقد تحقق بمفاتيح وبيانات منفصلة.',
    btnRefresh: 'تحديث',
    disclosureLabel: 'إفصاح تجريبي',
    disclosure: 'شبكة محلية اصطناعية. تعمل العقد الأربع على جهاز واحد؛ لم يثبت الاستقلال المؤسسي أو الجاهزية للإنتاج.',
    tabValidators: 'الشبكة وعقد التحقق',
    tabApps: 'التطبيقات المسجلة والمعاملات',
    tabGov: 'الحوكمة ومبادئ السلامة',
    validatorsTitle: 'عقد التحقق (CometBFT)',
    refreshLabel: 'آخر تحديث:',
    autoRefresh: 'تحديث تلقائي كل 5 ثوانٍ',
    appsTitle: 'التطبيقات المسجلة والمعاملات المثبتة',
    appsHint: 'التطبيقات المصرح لها بتسجيل ملخصات الأدلة وإجمالي الإيصالات.',
    govTitle: 'مبادئ حوكمة NextLedger',
    signIn: 'تسجيل الدخول عبر NextID',
    signOut: 'تسجيل الخروج',
    navDashboard: 'لوحة التحكم',
    portalHome: 'بوابة NextLife',
    node: 'عقدة تحقق',
    online: 'متصل',
    offline: 'غير متاح',
    synced: 'متزامن',
    syncing: 'جارٍ اللحاق',
    height: 'الارتفاع',
    version: 'إصدار CometBFT',
    blockTime: 'وقت آخر كتلة',
    moniker: 'اسم العقدة',
    hash: 'بصمة التطبيق',
    errorNet: 'حالة الشبكة غير متاحة.'
  }
};

const state = {
  lang: localStorage.getItem('nl_lang') || localStorage.getItem('nct_lang') || localStorage.getItem('nd_lang') || 'tr',
  activeTab: 'validators',
  config: null,
  oidcMode: false,
  accessToken: sessionStorage.getItem('nl_access_token') || null,
  modules: [],
  network: null
};

function t(key) {
  return (I18N[state.lang] && I18N[state.lang][key]) || I18N.tr[key] || key;
}

function escapeHtml(str) {
  return String(str ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

function formatTime(iso) {
  if (!iso) return '—';
  try {
    return new Date(iso).toLocaleString(state.lang === 'tr' ? 'tr-TR' : state.lang);
  } catch {
    return iso;
  }
}

function showToast(msg, isError = false) {
  const el = document.getElementById('feedback-toast');
  if (!el) return;
  el.textContent = msg;
  el.className = `toast ${isError ? 'toast-err' : 'toast-ok'}`;
}

function hideToast() {
  const el = document.getElementById('feedback-toast');
  if (el) el.className = 'toast hidden';
}

function applyLanguage(lang) {
  const safe = I18N[lang] ? lang : 'tr';
  state.lang = safe;
  localStorage.setItem('nl_lang', safe);
  document.documentElement.lang = safe;
  document.documentElement.dir = safe === 'ar' ? 'rtl' : 'ltr';
  document.querySelectorAll('[data-i18n]').forEach((el) => {
    const k = el.getAttribute('data-i18n');
    if (t(k)) el.textContent = t(k);
  });
  document.querySelectorAll('.lang-btn').forEach((btn) => {
    btn.classList.toggle('active', btn.dataset.lang === safe);
  });
  renderAuthControls();
  renderSidebarModules();
  if (state.network) renderNetwork();
}

/* ==========================================================================
   NextID OIDC PKCE + Silent SSO (Shared NextLife Profile Chip)
   ========================================================================== */

function base64Url(bytes) {
  let s = '';
  bytes.forEach((b) => { s += String.fromCharCode(b); });
  return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}

function parseJwtPayload(token) {
  try {
    const part = token.split('.')[1].replace(/-/g, '+').replace(/_/g, '/');
    return JSON.parse(atob(part));
  } catch {
    return null;
  }
}

function clearOidcTokens() {
  sessionStorage.removeItem('nl_access_token');
  sessionStorage.removeItem('nl_refresh_token');
  sessionStorage.removeItem('nl_id_token');
  state.accessToken = null;
}

async function startOidcLogin({ silent = false } = {}) {
  const { url, realm, clientId } = state.config.auth;
  const verifier = base64Url(crypto.getRandomValues(new Uint8Array(32)));
  const digest = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(verifier));
  const challenge = base64Url(new Uint8Array(digest));
  const stateVal = base64Url(crypto.getRandomValues(new Uint8Array(16)));

  sessionStorage.setItem('nl_pkce_verifier', verifier);
  sessionStorage.setItem('nl_oidc_state', stateVal);
  if (silent) {
    sessionStorage.setItem('nl_oidc_silent', '1');
  } else {
    sessionStorage.removeItem('nl_oidc_silent');
    sessionStorage.removeItem('nl_signed_out');
    sessionStorage.removeItem('nl_silent_sso_checked');
  }

  const params = new URLSearchParams({
    client_id: clientId,
    redirect_uri: `${window.location.origin}${BASE_PATH}/auth/callback`,
    response_type: 'code',
    scope: 'openid profile email',
    state: stateVal,
    code_challenge: challenge,
    code_challenge_method: 'S256'
  });
  if (silent) params.set('prompt', 'none');
  window.location.href = `${url.replace(/\/+$/, '')}/realms/${realm}/protocol/openid-connect/auth?${params}`;
}

async function handleOidcCallbackIfPresent() {
  if (!window.location.pathname.startsWith(`${BASE_PATH}/auth/callback`)) {
    return { handled: false, signedIn: false };
  }
  const params = new URLSearchParams(window.location.search);
  const error = params.get('error');
  const wasSilent = sessionStorage.getItem('nl_oidc_silent') === '1';
  sessionStorage.removeItem('nl_oidc_silent');

  if (error) {
    sessionStorage.removeItem('nl_pkce_verifier');
    sessionStorage.removeItem('nl_oidc_state');
    if (wasSilent) sessionStorage.setItem('nl_silent_sso_checked', '1');
    window.history.replaceState({}, '', `${BASE_PATH}/`);
    return { handled: true, signedIn: false };
  }

  const code = params.get('code');
  const returnedState = params.get('state');
  const expectedState = sessionStorage.getItem('nl_oidc_state');
  const verifier = sessionStorage.getItem('nl_pkce_verifier');
  if (!code || !verifier || returnedState !== expectedState) {
    sessionStorage.setItem('nl_silent_sso_checked', '1');
    window.history.replaceState({}, '', `${BASE_PATH}/`);
    return { handled: true, signedIn: false };
  }

  const { url, realm, clientId } = state.config.auth;
  const resp = await fetch(`${url.replace(/\/+$/, '')}/realms/${realm}/protocol/openid-connect/token`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({
      grant_type: 'authorization_code',
      client_id: clientId,
      code,
      redirect_uri: `${window.location.origin}${BASE_PATH}/auth/callback`,
      code_verifier: verifier
    })
  });
  const data = await resp.json();
  if (resp.ok && data.access_token) {
    state.accessToken = data.access_token;
    sessionStorage.setItem('nl_access_token', data.access_token);
    if (data.refresh_token) sessionStorage.setItem('nl_refresh_token', data.refresh_token);
    if (data.id_token) sessionStorage.setItem('nl_id_token', data.id_token);
    sessionStorage.removeItem('nl_signed_out');
    sessionStorage.removeItem('nl_silent_sso_checked');
  } else {
    sessionStorage.setItem('nl_silent_sso_checked', '1');
  }
  window.history.replaceState({}, '', `${BASE_PATH}/`);
  return { handled: true, signedIn: Boolean(state.accessToken) };
}

function signOutOidc() {
  const idToken = sessionStorage.getItem('nl_id_token');
  clearOidcTokens();
  sessionStorage.setItem('nl_signed_out', '1');
  sessionStorage.removeItem('nl_silent_sso_checked');
  const { url, realm } = state.config.auth;
  const params = new URLSearchParams({ post_logout_redirect_uri: `${window.location.origin}${BASE_PATH}/` });
  if (idToken) params.set('id_token_hint', idToken);
  window.location.href = `${url.replace(/\/+$/, '')}/realms/${realm}/protocol/openid-connect/logout?${params}`;
}

function initialsOf(name) {
  return String(name || 'NL')
    .split(/[._\-\s@]+/)
    .filter(Boolean)
    .slice(0, 2)
    .map((part) => part.charAt(0).toUpperCase())
    .join('') || 'NL';
}

function renderAuthControls() {
  const box = document.getElementById('auth-controls');
  if (!box) return;
  box.innerHTML = '';
  if (state.oidcMode && state.accessToken) {
    const payload = parseJwtPayload(state.accessToken);
    const displayName = payload?.name || payload?.preferred_username || payload?.sub || 'NextID User';
    const chip = document.createElement('div');
    chip.className = 'profile-chip';
    chip.innerHTML = `<span class="avatar" aria-hidden="true">${escapeHtml(initialsOf(displayName))}</span><span class="profile-name">${escapeHtml(displayName)}</span>`;
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'profile-logout';
    btn.textContent = t('signOut');
    btn.onclick = signOutOidc;
    chip.append(btn);
    box.append(chip);
  } else if (state.oidcMode) {
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'btn btn-primary';
    btn.textContent = t('signIn');
    btn.onclick = () => startOidcLogin({ silent: false });
    box.append(btn);
  }
}

/* ==========================================================================
   Shared NextLife Left Sidebar
   ========================================================================== */

async function loadNextLifeModules() {
  try {
    const res = await fetch('/api/modules', { cache: 'no-store' });
    if (res.ok) {
      const data = await res.json();
      state.modules = Array.isArray(data) ? data : (Array.isArray(data.modules) ? data.modules : []);
    }
  } catch {
    state.modules = [];
  }
  renderSidebarModules();
}

function renderSidebarModules() {
  const nav = document.getElementById('nextlife-modules');
  if (!nav) return;
  nav.innerHTML = '';

  const homeUrl = state.config?.portalHomeUrl || '/home';
  const sections = [
    {
      title: 'Kontrol Merkezi',
      items: [{ id: 'home', label: t('navDashboard'), url: homeUrl, icon: '⌂', description: t('portalHome') }]
    }
  ];

  const modules = state.modules.length
    ? state.modules
    : [{ id: 'nextledger', label: 'NextLedger', url: `${BASE_PATH}/`, section: 'Güvenlik ve Yönetişim', icon: 'NL' }];

  const grouped = new Map();
  const sectionOrder = [];
  modules.forEach((m) => {
    const sec = m.section || m.category || 'Güvenlik ve Yönetişim';
    if (!grouped.has(sec)) {
      grouped.set(sec, []);
      sectionOrder.push(sec);
    }
    grouped.get(sec).push({
      id: m.id,
      label: m.label || m.name || m.title || m.id,
      url: m.url || m.entryUrl || `/${m.id}`,
      icon: m.icon || m.shortCode || String(m.label || m.name || m.id || 'NL').replace(/^Next/i, '').slice(0, 2).toUpperCase(),
      description: m.description || m.label || m.name || m.id
    });
  });

  sectionOrder.forEach((title) => sections.push({ title, items: grouped.get(title) }));

  sections.forEach((sec) => {
    const sectionEl = document.createElement('section');
    sectionEl.className = 'nav-section';
    const heading = document.createElement('h2');
    heading.textContent = sec.title;
    sectionEl.append(heading);

    sec.items.forEach((item) => {
      const a = document.createElement('a');
      if (item.id === 'nextledger') {
        a.className = 'active';
        a.setAttribute('aria-current', 'page');
      }
      a.href = item.url || '#';
      a.title = item.description || item.label;

      const iconEl = document.createElement('span');
      iconEl.className = 'nav-icon';
      iconEl.setAttribute('aria-hidden', 'true');
      iconEl.textContent = item.icon;

      const labelEl = document.createElement('span');
      labelEl.className = 'nav-label';
      labelEl.textContent = item.label;

      a.append(iconEl, labelEl);
      sectionEl.append(a);
    });
    nav.append(sectionEl);
  });
}

/* ==========================================================================
   NextLedger Live Data Rendering
   ========================================================================== */

function renderNetwork() {
  const data = state.network;
  if (!data) return;

  const nodes = Array.isArray(data.nodes) ? data.nodes : [];
  const onlineCount = nodes.filter((n) => n.available).length;
  const totalNodes = nodes.length || 4;
  const requiredVotes = data.required_votes ?? 3;
  const apps = Array.isArray(data.ledger?.applications) ? data.ledger.applications : [];
  const receiptCount = data.ledger?.receipt_count ?? 0;
  const maxHeight = nodes.reduce((acc, n) => {
    const h = Number(n.status?.sync_info?.latest_block_height || 0);
    return h > acc ? h : acc;
  }, 0);

  const strip = document.getElementById('summary-strip');
  if (strip) {
    strip.innerHTML = `
      <article class="metric-card"><span>Zincir Kimliği</span><strong style="font-size:0.95rem;word-break:break-all;">${escapeHtml(data.chain_id || '—')}</strong></article>
      <article class="metric-card"><span>Erişilen Düğümler</span><strong>${onlineCount} / ${totalNodes}</strong></article>
      <article class="metric-card"><span>Gerekli Oy (Quorum)</span><strong>${requiredVotes} / ${totalNodes}</strong></article>
      <article class="metric-card"><span>Kayıtlı Uygulamalar</span><strong>${apps.length}</strong></article>
      <article class="metric-card"><span>Zincire İşlenen İşlem</span><strong>${receiptCount}</strong></article>
      <article class="metric-card"><span>Son Blok Yüksekliği</span><strong>${maxHeight || '—'}</strong></article>
    `;
  }

  const quorumPill = document.getElementById('quorum-pill');
  if (quorumPill) {
    const healthyQuorum = onlineCount >= requiredVotes;
    quorumPill.className = `nct-pill ${healthyQuorum ? 'approved' : 'danger'}`;
    quorumPill.textContent = `${healthyQuorum ? '✓' : '⚠'} ${onlineCount}/${totalNodes} Aktif · ${requiredVotes}/${totalNodes} Quorum`;
  }

  const updatedEl = document.getElementById('updated-time');
  if (updatedEl) {
    updatedEl.textContent = new Date().toLocaleTimeString(state.lang === 'tr' ? 'tr-TR' : state.lang);
  }

  const grid = document.getElementById('validators-grid');
  if (grid) {
    grid.innerHTML = nodes.map((node) => {
      const info = node.status?.node_info || {};
      const sync = node.status?.sync_info || {};
      const synced = node.available && !sync.catching_up;
      return `
        <article class="nl-node-card">
          <div class="nl-node-head">
            <h3>${escapeHtml(t('node'))} ${Number(node.index) + 1}</h3>
            <div style="display:flex;gap:6px;flex-wrap:wrap;">
              <span class="nct-pill ${node.available ? 'approved' : 'danger'}">${escapeHtml(node.available ? t('online') : t('offline'))}</span>
              ${node.available ? `<span class="nct-pill ${synced ? 'approved' : 'warning'}">${escapeHtml(synced ? t('synced') : t('syncing'))}</span>` : ''}
            </div>
          </div>
          <div class="nl-node-kv-grid">
            <div class="nl-node-kv"><span>${escapeHtml(t('height'))}</span><strong>${escapeHtml(sync.latest_block_height || '—')}</strong></div>
            <div class="nl-node-kv"><span>${escapeHtml(t('moniker'))}</span><code>${escapeHtml(info.moniker || `node${node.index}`)}</code></div>
            <div class="nl-node-kv"><span>${escapeHtml(t('version'))}</span><code>CometBFT ${escapeHtml(info.version || '—')}</code></div>
            <div class="nl-node-kv"><span>${escapeHtml(t('blockTime'))}</span><strong>${escapeHtml(formatTime(sync.latest_block_time))}</strong></div>
            <div class="nl-node-kv nl-node-hash"><span>${escapeHtml(t('hash'))}</span><code>${escapeHtml(sync.latest_app_hash || '—')}</code></div>
          </div>
        </article>
      `;
    }).join('');
  }

  const appsEl = document.getElementById('apps-content');
  if (appsEl) {
    const rows = apps.length
      ? apps.map((a) => `
          <tr>
            <td><code>#${escapeHtml(a.id)}</code></td>
            <td><strong>${escapeHtml(a.name)}</strong></td>
            <td><span class="nct-pill approved">✓ Kayıtlı Kaynak Uygulama</span></td>
            <td><code>${escapeHtml(data.chain_id)}</code></td>
          </tr>
        `).join('')
      : '<tr><td colspan="4" class="muted">Henüz kayıtlı uygulama yok.</td></tr>';

    appsEl.innerHTML = `
      <table class="nl-table">
        <thead>
          <tr>
            <th>Uygulama ID</th>
            <th>Kaynak Uygulama</th>
            <th>Durum</th>
            <th>Bağlı Zincir</th>
          </tr>
        </thead>
        <tbody>${rows}</tbody>
      </table>
      <div class="nct-action-card" style="margin-top:16px;">
        <h3>Zincir İşlem Özeti</h3>
        <div class="nct-kv"><strong>İşlenen Toplam İşlem (Makbuz):</strong> ${receiptCount}</div>
        <div class="nct-kv"><strong>Çalışma Modu:</strong> <code>${escapeHtml(data.mode || 'LOCAL_SYNTHETIC_PILOT')}</code></div>
        <div class="nct-kv"><strong>Bağımsız Dahil Etme Kanıtı (Inclusion Proof):</strong> <code>${String(Boolean(data.proof_verified))}</code> (yerel onaylı durum doğrulanır)</div>
      </div>
    `;
  }

  const govEl = document.getElementById('governance-grid');
  if (govEl) {
    govEl.innerHTML = `
      <article class="nct-gov-card">
        <h4>BFT Konsensüs Çoğunluğu</h4>
        <div><strong>${requiredVotes} / ${totalNodes}</strong> doğrulayıcı oyu zorunludur.</div>
        <div class="muted">Dört ayrı anahtar ve yerel veri diziniyle CometBFT blok zinciri çalışır.</div>
      </article>
      <article class="nct-gov-card">
        <h4>Bütünlük ≠ Kaynak Doğruluğu / İnsan Faydası</h4>
        <div><code>NextLedger</code> yalnızca kayıt bütünlüğünü ve zaman sırasını güvence altına alır.</div>
        <div class="muted">Kaynak doğruluğu insan incelemesine, gerçek insan faydası ölçümü ise <code>NextResult</code> modülüne aittir.</div>
      </article>
      <article class="nct-gov-card">
        <h4>Kurumsal Bağımsızlık Beyanı</h4>
        <div>Bağımsız Kurumlar: <code>${String(Boolean(data.independent_institutions))}</code></div>
        <div class="muted">Yerel pilot modunda dört düğüm aynı makinede çalışır; üretime geçiş için ayrı kurumsal düğümler gerekir.</div>
      </article>
      <article class="nct-gov-card">
        <h4>Kanıt Doğrulama Durumu</h4>
        <div><code>proof_verified: ${String(Boolean(data.proof_verified))}</code></div>
        <div class="muted">Özel makbuz ve gönderim uç noktaları Bearer belirteciyle korunur; kamuya açık uç nokta yalnızca salt-okunur ağ telemetrisidir.</div>
      </article>
    `;
  }
}

async function refreshNetwork() {
  try {
    const res = await fetch(`${BASE_PATH}/api/v1/network`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    state.network = await res.json();
    hideToast();
    renderNetwork();
  } catch {
    showToast(t('errorNet'), true);
  }
}

function switchTab(tab) {
  state.activeTab = tab;
  document.querySelectorAll('.tab-btn').forEach((btn) => {
    const active = btn.dataset.tab === tab;
    btn.classList.toggle('active', active);
    btn.setAttribute('aria-selected', String(active));
  });
  ['validators', 'applications', 'governance'].forEach((id) => {
    document.getElementById(`tab-${id}`)?.classList.toggle('hidden', id !== tab);
  });
}

function initSidebarToggle() {
  const toggle = document.getElementById('sidebar-toggle');
  const sidebar = document.getElementById('nl-sidebar');
  const backdrop = document.getElementById('sidebar-backdrop');
  if (!toggle || !sidebar) return;
  const setOpen = (open) => {
    sidebar.classList.toggle('open', open);
    backdrop?.classList.toggle('hidden', !open);
    toggle.setAttribute('aria-pressed', String(open));
  };
  toggle.onclick = () => setOpen(!sidebar.classList.contains('open'));
  backdrop?.addEventListener('click', () => setOpen(false));
}

async function bootstrap() {
  initSidebarToggle();
  const logo = document.getElementById('brand-logo');
  logo?.addEventListener('error', () => {
    logo.classList.add('hidden');
    document.getElementById('brand-fallback')?.classList.remove('hidden');
  });

  document.querySelectorAll('.lang-btn').forEach((btn) => {
    btn.onclick = () => applyLanguage(btn.dataset.lang);
  });
  document.querySelectorAll('.tab-btn').forEach((btn) => {
    btn.onclick = () => switchTab(btn.dataset.tab);
  });
  document.getElementById('hero-refresh')?.addEventListener('click', () => refreshNetwork());

  try {
    const cfgRes = await fetch(`${BASE_PATH}/assets/runtime-config.json`, { cache: 'no-store' });
    if (cfgRes.ok) {
      state.config = await cfgRes.json();
      state.oidcMode = Boolean(state.config?.auth?.enabled);
      if (state.config?.portalHomeUrl) {
        const homeLink = document.getElementById('portal-home-link');
        if (homeLink) homeLink.href = state.config.portalHomeUrl;
      }
    }
  } catch {
    state.oidcMode = false;
  }

  applyLanguage(state.lang);

  if (state.oidcMode) {
    const cb = await handleOidcCallbackIfPresent();
    if (!cb.signedIn && !state.accessToken && sessionStorage.getItem('nl_signed_out') !== '1' && sessionStorage.getItem('nl_silent_sso_checked') !== '1') {
      await startOidcLogin({ silent: true });
      return;
    }
  }

  renderAuthControls();
  await Promise.all([loadNextLifeModules(), refreshNetwork()]);
  setInterval(refreshNetwork, 5000);
}

bootstrap();
