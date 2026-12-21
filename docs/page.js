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
