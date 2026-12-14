'use strict';

(() => {
  const picker = document.querySelector('.language-picker');
  const trigger = picker?.querySelector('summary');
  trigger?.addEventListener('click', event => {
    event.preventDefault();
    picker.open = !picker.open;
  });

  const choices = [...document.querySelectorAll('.language-picker a[hreflang]')];
  const cookieName = 'dxcluster_lang';
  const secure = location.protocol === 'https:' ? '; Secure' : '';

  for (const choice of choices) {
    choice.addEventListener('click', () => {
      try {
        document.cookie = `${cookieName}=${choice.hreflang}; Path=/; Max-Age=31536000; SameSite=Lax${secure}`;
      } catch {
        // The link still works when the browser blocks cookies.
      }
    });
  }

  try {
    // The bare homepage can restore a preference. Each language URL stays directly accessible.
    if (location.pathname === '/' && document.documentElement.lang === 'en') {
      const saved = document.cookie.split('; ').find(entry => entry.startsWith(`${cookieName}=`));
      const language = saved?.slice(cookieName.length + 1);
      const choice = choices.find(link => link.hreflang === language && language !== 'en');
      if (choice) location.replace(choice.href + location.hash);
    }
  } catch {
    // The language links also work in a browser that blocks cookies.
  }
})();
