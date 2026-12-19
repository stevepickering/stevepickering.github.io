(() => {
  const menu = document.querySelector('.sp-nav');
  if (!menu) return;
  const closeOthers = keep => {
    for (const group of menu.querySelectorAll('details[open]')) {
      if (group !== keep) group.open = false;
    }
  };
  menu.querySelectorAll('details').forEach(group => {
    group.addEventListener('toggle', () => { if (group.open) closeOthers(group); });
  });
  document.addEventListener('click', event => closeOthers(event.target.closest('.sp-nav details')));
  document.addEventListener('focusin', event => closeOthers(event.target.closest('.sp-nav details')));
  document.addEventListener('keydown', event => {
    const current = menu.querySelector('details[open]');
    if (event.key === 'Escape' && current) {
      current.open = false;
      current.querySelector('summary').focus();
    }
  });
})();
