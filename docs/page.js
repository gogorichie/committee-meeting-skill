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

const examples = document.querySelectorAll('.comparison article');
const topics = document.querySelectorAll('[data-topic]');
function showExample(topic) {
  examples.forEach(article => { article.hidden = article.id !== topic; });
  topics.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.topic === topic)));
}
topics.forEach(button => button.addEventListener('click', () => showExample(button.dataset.topic)));
showExample(topics[0].dataset.topic);
document.querySelector('.choices').hidden = false;

// Keep the download in view when a reader chooses an assistant.
document.querySelectorAll('[data-guide]').forEach(link => {
  link.addEventListener('click', () => {
    document.getElementById(link.dataset.guide).open = true;
  });
});

const copy = document.querySelector('#copy');
const statusText = document.querySelector('[role=status]');
const sample = document.querySelector('#sample');
copy.hidden = false;
copy.addEventListener('click', async () => {
  try {
    await navigator.clipboard.writeText(sample.textContent);
    statusText.textContent = 'Copied. Paste into your chat.';
  } catch {
    const range = document.createRange();
    range.selectNodeContents(sample);
    const selection = window.getSelection();
    selection.removeAllRanges();
    selection.addRange(range);
    statusText.textContent = 'Copy the selected text manually.';
  }
});
