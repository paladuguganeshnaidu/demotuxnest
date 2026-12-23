const button = document.querySelector('.mobile-menu-btn');
const menu = document.querySelector('#main-nav');

function showMenu(open) {
  button.setAttribute('aria-expanded', String(open));
  menu.classList.toggle('open', open);
}

button.addEventListener('click', () => showMenu(!menu.classList.contains('open')));
document.addEventListener('click', event => {
  if (!button.contains(event.target)) showMenu(false);
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menu.classList.contains('open')) {
    showMenu(false);
    button.focus();
  }
});
menu.querySelectorAll('a').forEach(link => {
  if (link.pathname === location.pathname && !link.hash) link.setAttribute('aria-current', 'page');
});

const code = document.querySelector('.code-content code');
if (code && navigator.clipboard) {
  const copy = document.createElement('button');
  copy.className = 'copy';
  copy.textContent = 'Copy code';
  copy.setAttribute('aria-live', 'polite');
  document.querySelector('.code-header').append(copy);
  copy.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(code.textContent);
      copy.textContent = 'Copied';
    } catch {
      const selection = getSelection();
      selection.selectAllChildren(code);
      copy.textContent = 'Selected for copying';
    }
    setTimeout(() => { copy.textContent = 'Copy code'; }, 2400);
  });
}
