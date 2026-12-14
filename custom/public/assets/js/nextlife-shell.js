(() => {
/* NextCode private analysis display. This renderer does not grant access. */
const nextCodePrivateAnalysis = (() => {
  const sourceScopeId = /^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$/;
  const instanceStates = ['draft', 'in-review', 'approved'];
  const disabledLabels = {
    en: ['Private analyses', 'Private analysis access is not configured for this workspace.'],
    tr: ['Özel analizler', 'Bu çalışma alanında özel analiz erişimi henüz yapılandırılmadı.'],
    de: ['Private Analysen', 'Der Zugriff auf private Analysen ist für diesen Arbeitsbereich nicht eingerichtet.'],
    ar: ['التحليلات الخاصة', 'لم يُضبط الوصول إلى التحليلات الخاصة في مساحة العمل هذه.'],
    ku: ['Analîzên taybet', 'Gihîştina analîzên taybet ji bo vê qada karê nehatiye sazkirin.'],
    es: ['Análisis privados', 'El acceso a los análisis privados no está configurado en este espacio de trabajo.'],
    zh: ['私有分析', '此工作区尚未配置私有分析访问权限。'],
    ja: ['非公開分析', 'このワークスペースには非公開分析へのアクセスが設定されていません。']
  };
  const detailsLabels = {
    en: ['Analysis not available in this workspace.', 'Revision'],
    tr: ['Bu çalışma alanında analiz görüntülenemiyor.', 'Sürüm']
  };

  function text(value, max) {
    return typeof value === 'string' && value.length > 0 && value.length <= max;
  }
  function validScopeId(value) {
    return typeof value === 'string' && value.match(sourceScopeId)?.[0] === value;
  }
  function scope(value) {
    return value && typeof value === 'object' &&
      validScopeId(value.institution) && validScopeId(value.workspace);
  }
  function viewModel(expectedScope, response) {
    if (expectedScope == null && response == null) return {kind:'disabled'};
    if (!scope(expectedScope) || !scope(response) || response.institution !== expectedScope.institution ||
        response.workspace !== expectedScope.workspace || response.kind !== 'record' ||
        !Number.isSafeInteger(response.revision) || response.revision < 1 ||
        !instanceStates.includes(response.phase) || !text(response.title, 256) || !text(response.body, 32768)) {
      return {kind:'unavailable'};
    }
    return {kind:'record', revision:response.revision, phase:response.phase,
      title:response.title, body:response.body};
  }
  function mount(workspace, expectedScope, response, locale) {
    const doc = workspace.ownerDocument;
    const area = doc.createElement('details');
    area.setAttribute('data-nextcode-private-analysis','');
    const lang = (locale || 'en').toLowerCase().split('-')[0];
    const labels = Object.hasOwn(disabledLabels, lang) ? disabledLabels[lang] : disabledLabels.en;
    const extras = Object.hasOwn(detailsLabels, lang) ? detailsLabels[lang] : detailsLabels.en;
    const data = viewModel(expectedScope, response);
    const heading = doc.createElement('summary');
    heading.textContent = labels[0];
    area.append(heading);
    if (data.kind === 'record') {
      const title = doc.createElement('h2'); title.textContent = data.title;
      const rev = doc.createElement('p'); rev.textContent = extras[1] + ' ' + data.revision;
      const body = doc.createElement('pre'); body.textContent = data.body;
      area.append(title, rev, body);
    } else {
      const message = doc.createElement('p');
      message.setAttribute('role','status');
      message.textContent = data.kind === 'disabled' ? labels[1] : extras[0];
      area.append(message);
    }
    const previous = [...workspace.children].find(el => el.hasAttribute('data-nextcode-private-analysis'));
    if (previous) previous.replaceWith(area);
    else workspace.prepend(area);
    return area;
  }
  return {viewModel, mount};
})();
/* NextCode-Core v17 custom/header adapter; native Git views and actions stay mounted. */
if (typeof module !== 'undefined' && module.exports) {
  module.exports = nextCodePrivateAnalysis;
} else (() => {
  const navbar=document.querySelector('#navbar');
  if(!navbar||document.querySelector('#nd-code-sidebar'))return;
  // A future scope-checked backend will supply content. Current mounting never reads browser data.
  const workspace=document.querySelector('.page-content.repository.file.list');
  if(workspace)nextCodePrivateAnalysis.mount(workspace,null,null,document.documentElement.lang);
  const tr=document.documentElement.lang.startsWith('tr');
  const sidebar=document.createElement('aside');sidebar.id='nd-code-sidebar';sidebar.setAttribute('aria-label','NextLife');
  const brand=document.createElement('a');brand.href='/home';brand.className='nd-code-brand';brand.textContent='NextLife';
  const title=document.createElement('strong');title.textContent='NextCode';
  const filter=document.createElement('input');filter.type='search';filter.placeholder=tr?'Menüde ara':'Search menu';filter.setAttribute('aria-label',filter.placeholder);
  const nav=document.createElement('nav');
  const logo=navbar.querySelector('#navbar-logo');
  const addLink=(label,path)=>{const link=document.createElement('a');link.href=path;link.textContent=label;if(path.replace(/\/$/,'')==='/nextcode')link.setAttribute('aria-current','page');nav.append(link);};
  const render=(modules)=>{
    nav.replaceChildren();addLink('NextLife','/home');addLink('NextSupport','/nextsupport');addLink('NextDesign','/nextdesign');
    const groups=new Map();
    for(const module of modules){const id=(module.id||'').toLowerCase();if(['home','nextlife','nextsupport','nextdesign'].includes(id))continue;
      const section=['nextcode','nextdeveloper'].includes(id)?(tr?'Geliştirici':'Developer'):(module.section||module.category||(tr?'Diğer':'Other'));
      if(!groups.has(section))groups.set(section,[]);groups.get(section).push(module);
    }
    for(const [section,items] of groups){const heading=document.createElement('h2');heading.textContent=section;nav.append(heading);for(const module of items)addLink(module.label||module.name||module.id,module.url||module.entryUrl||'/'+module.id);}
  };
  render([]);
  fetch('/api/modules',{credentials:'same-origin',cache:'no-store'}).then(response=>{if(!response.ok)throw new Error('menu');return response.json();}).then(data=>render(Array.isArray(data.modules)?data.modules:[])).catch(()=>{const status=document.createElement('p');status.textContent=tr?'Modül menüsü yüklenemedi.':'Module menu could not be loaded.';nav.append(status);});
  filter.addEventListener('input',()=>{for(const link of nav.querySelectorAll('a'))link.hidden=!link.textContent.toLocaleLowerCase().includes(filter.value.toLocaleLowerCase());});
  const toggle=document.createElement('button');toggle.type='button';toggle.id='nd-code-toggle';toggle.textContent='☰';toggle.setAttribute('aria-label',tr?'NextCode menüsünü aç/kapat':'Toggle NextCode menu');toggle.setAttribute('aria-controls',sidebar.id);toggle.setAttribute('aria-expanded','false');
  const backdrop=document.createElement('button');backdrop.type='button';backdrop.className='nd-code-backdrop';backdrop.setAttribute('aria-label',tr?'Menüyü kapat':'Close menu');backdrop.hidden=true;
  const close=()=>{document.body.classList.remove('nd-code-menu-open');toggle.setAttribute('aria-expanded','false');backdrop.hidden=true;};
  toggle.addEventListener('click',()=>{const open=document.body.classList.toggle('nd-code-menu-open');toggle.setAttribute('aria-expanded',String(open));backdrop.hidden=!open;});
  backdrop.addEventListener('click',close);document.addEventListener('keydown',event=>{if(event.key==='Escape')close();});
  if(logo){logo.setAttribute('aria-label','NextLife');logo.replaceChildren();const image=document.createElement('img');image.src='/assets/logos/logo.svg';image.alt='NextLife';image.addEventListener('error',()=>{logo.textContent='NextLife';},{once:true});logo.append(image);}
  sidebar.append(brand,title,filter,nav);document.body.prepend(sidebar,backdrop);navbar.prepend(toggle);document.body.classList.add('nd-forgejo-shell');
})();
})();
