const selector = document.querySelector('#selector');
const channels = [...selector.querySelectorAll('input')];
const experience = document.querySelector('#experience');
const action = document.querySelector('.primary span');

function select(channel) {
  channel.checked = true;
  for (const input of channels) {
    document.getElementById(input.getAttribute('aria-controls')).hidden = input !== channel;
  }
  document.querySelectorAll('.product[hidden] video').forEach(video => video.pause());
  experience.hidden = channel.value !== 'about';
  const name = channel.labels[0].textContent;
  action.textContent = experience.hidden ? 'View ' + name : name;
}

function syncTarget() {
  const target = document.getElementById(location.hash.slice(1));
  const channel = channels.find(input => input.getAttribute('aria-controls') === target?.id);
  if (channel || experience.contains(target)) {
    select(channel || channels[0]);
    target.scrollIntoView();
  }
}

selector.addEventListener('change', event => {
  select(event.target);
  // Keep the keys within reach while revealing the new section.
  if (selector.getBoundingClientRect().top > innerHeight * .3) {
    selector.scrollIntoView();
  }
});
window.addEventListener('hashchange', syncTarget);
document.querySelector('nav a[href="#experience"]').addEventListener('click', () => select(channels[0]));
select(selector.querySelector(':checked'));
syncTarget();
