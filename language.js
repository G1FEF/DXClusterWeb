'use strict';

(() => {
  const disclosure = document.querySelector('details.language-picker');
  const summary = disclosure?.querySelector('summary');
  const options = disclosure?.querySelector('ul');
  if (!summary || !options) return;

  const picker = document.createElement('div');
  const trigger = document.createElement('button');
  picker.className = disclosure.className;
  trigger.type = 'button';
  options.id = 'language-options';
  trigger.setAttribute('aria-controls', options.id);

  function setOpen(open) {
    options.hidden = !open;
    trigger.setAttribute('aria-expanded', String(open));
  }

  setOpen(disclosure.open);
  trigger.addEventListener('click', () => setOpen(options.hidden));
  trigger.append(...summary.childNodes);
  picker.append(trigger, options);
  disclosure.replaceWith(picker);

  picker.addEventListener('keydown', event => {
    if (event.key === 'Escape' && !options.hidden) {
      event.preventDefault();
      setOpen(false);
      trigger.focus();
    }
  });

  const choices = [...options.querySelectorAll('a[hreflang]')];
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
