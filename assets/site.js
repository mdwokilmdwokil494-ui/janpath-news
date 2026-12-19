(function () {
  const menuButton = document.querySelector('.nav__menu');
  const navLinks = document.getElementById('navLinks');

  if (menuButton && navLinks) {
    menuButton.addEventListener('click', function () {
      const isOpen = navLinks.classList.toggle('is-open');
      menuButton.setAttribute('aria-expanded', String(isOpen));
      menuButton.setAttribute('aria-label', isOpen ? 'मेन्यू बंद करें' : 'मेन्यू खोलें');
    });

    navLinks.addEventListener('click', function (event) {
      if (event.target.closest('a')) {
        navLinks.classList.remove('is-open');
        menuButton.setAttribute('aria-expanded', 'false');
        menuButton.setAttribute('aria-label', 'मेन्यू खोलें');
      }
    });
  }

  var today = new Date();
  document.querySelectorAll('[data-today]').forEach(function (el) {
    try {
      var long = el.getAttribute('data-today') === 'long';
      el.textContent = today.toLocaleDateString('hi-IN', long
        ? { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric', timeZone: 'Asia/Kolkata' }
        : { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'Asia/Kolkata' });
    } catch (e) {}
  });
})();
