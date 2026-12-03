/* NextCode-Core v17 custom/header adapter; native Git views and actions stay mounted. */
(() => {
  const navbar=document.querySelector('#navbar');
  if(!navbar||document.querySelector('#nd-code-sidebar'))return;
  const tr=document.documentElement.lang.startsWith('tr');
  const sidebar=document.createElement('aside');sidebar.id='nd-code-sidebar';sidebar.setAttribute('aria-label','NextCode');
  const brand=document.createElement('a');brand.href='/home';brand.className='nd-code-brand';brand.textContent='NextLife';
  const title=document.createElement('strong');title.textContent='NextCode';
  const filter=document.createElement('input');filter.type='search';filter.placeholder=tr?'Menüde ara':'Search menu';filter.setAttribute('aria-label',filter.placeholder);
  const nav=document.createElement('nav');
  // Reuse only links rendered by Core, including its feature/permission conditions.
  const logo=navbar.querySelector('#navbar-logo');
  if(logo){const dashboard=logo.cloneNode(false);dashboard.removeAttribute('id');dashboard.className='';dashboard.textContent=tr?'Pano':'Dashboard';if(location.pathname===new URL(dashboard.href,location.href).pathname)dashboard.setAttribute('aria-current','page');nav.append(dashboard);}
  for(const link of navbar.querySelectorAll('.navbar-left > a:not(#navbar-logo)')){link.classList.remove('item');nav.append(link);}
  const admin=navbar.querySelector('.navbar-right a[href$="/admin"]');
  if(admin){const link=admin.cloneNode(true);link.className='';nav.append(link);}
  filter.addEventListener('input',()=>{for(const link of nav.children)link.hidden=!link.textContent.toLocaleLowerCase().includes(filter.value.toLocaleLowerCase());});
  const toggle=document.createElement('button');toggle.type='button';toggle.id='nd-code-toggle';toggle.textContent='☰';toggle.setAttribute('aria-label',tr?'NextCode menüsünü aç/kapat':'Toggle NextCode menu');toggle.setAttribute('aria-controls',sidebar.id);toggle.setAttribute('aria-expanded','false');
  const backdrop=document.createElement('button');backdrop.type='button';backdrop.className='nd-code-backdrop';backdrop.setAttribute('aria-label',tr?'Menüyü kapat':'Close menu');backdrop.hidden=true;
  const close=()=>{document.body.classList.remove('nd-code-menu-open');toggle.setAttribute('aria-expanded','false');backdrop.hidden=true;};
  toggle.addEventListener('click',()=>{const open=document.body.classList.toggle('nd-code-menu-open');toggle.setAttribute('aria-expanded',String(open));backdrop.hidden=!open;});
  backdrop.addEventListener('click',close);document.addEventListener('keydown',event=>{if(event.key==='Escape')close();});
  if(logo){logo.href='/home';logo.setAttribute('aria-label','NextLife');logo.replaceChildren();const image=document.createElement('img');image.src='/assets/logos/logo.svg';image.alt='NextLife';image.addEventListener('error',()=>{logo.textContent='NextLife';},{once:true});logo.append(image);}
  sidebar.append(brand,title,filter,nav);document.body.prepend(sidebar,backdrop);navbar.prepend(toggle);document.body.classList.add('nd-forgejo-shell');
})();
