/* NextCode-Core v17 custom/header adapter; native Git views and actions stay mounted. */
(() => {
  const navbar=document.querySelector('#navbar');
  if(!navbar||document.querySelector('#nd-code-sidebar'))return;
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
