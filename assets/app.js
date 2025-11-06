(function(){
  const btn = document.getElementById('toggleTheme');
  const link = document.getElementById('theme-css');
  const THEMES = ['mint','ocean','rose','amber','violet'];
  function getTheme(){
    const u = new URL(window.location.href);
    const qs = u.searchParams.get('theme');
    return qs || localStorage.getItem('theme') || 'mint';
  }
  function setTheme(t){
    localStorage.setItem('theme', t);
    const href = link.getAttribute('href');
    const base = href.replace(/(assets\/themes\/).*?(\.css)/,'$1'+t+'$2');
    link.setAttribute('href', base);
  }
  btn && btn.addEventListener('click', function(){
    const cur = getTheme();
    const idx = THEMES.indexOf(cur);
    const next = THEMES[(idx+1)%THEMES.length];
    setTheme(next);
  });
  setTheme(getTheme());

  // Build TOC
  const toc = document.getElementById('toc-list');
  if (toc){
    const headers = document.querySelectorAll('article h2, article h3');
    headers.forEach((h,i)=>{
      const id = h.id || ('h-'+i);
      h.id = id;
      const li = document.createElement('li');
      const a = document.createElement('a');
      a.href = '#'+id;
      a.textContent = h.textContent;
      li.appendChild(a);
      toc.appendChild(li);
    });
  }

  // Back to top smooth
  document.querySelectorAll('a[href="#top"]').forEach(a=>{
    a.addEventListener('click', (e)=>{ e.preventDefault(); window.scrollTo({top:0, behavior:'smooth'}); });
  });
})();