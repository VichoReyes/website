const picker = document.getElementById('language-picker');
const select = picker.querySelector('select');
select.addEventListener('change', () => window.location.assign(select.value));
window.addEventListener('pageshow', () => {
  select.value = select.querySelector('option[selected]').value;
});
picker.hidden = false;
