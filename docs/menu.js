const menu = document.querySelector('#links');
const toggle = document.querySelector('#toggle');
function showMenu(open) {
  menu.hidden = !open;
  toggle.setAttribute('aria-expanded', String(open));
  toggle.textContent = open ? 'Close' : 'Menu';
}
const compact = window.matchMedia('(max-width: 900px)');
function resetMenu() {
  toggle.hidden = !compact.matches;
  showMenu(!compact.matches);
}
compact.addEventListener('change', resetMenu);
resetMenu();
toggle.addEventListener('click', () => showMenu(menu.hidden));
menu.addEventListener('click', resetMenu);
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && compact.matches && !menu.hidden) {
    showMenu(false);
    toggle.focus();
  }
});
