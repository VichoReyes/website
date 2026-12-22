const select = document.getElementById('language-picker');
select.addEventListener('change', () => window.location.assign(select.value));
window.addEventListener('pageshow', () => {
  select.value = select.querySelector('option[selected]').value;
});
select.hidden = false;
