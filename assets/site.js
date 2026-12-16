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

  document.querySelectorAll('.subscribe__form').forEach(function (form) {
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      const note = form.parentElement.querySelector('.subscribe__note');
      if (note) {
        note.textContent = 'धन्यवाद। यह डेमो फ़ॉर्म है, इसलिए ईमेल दर्ज नहीं किया गया।';
      }
    });
  });

  document.querySelectorAll('.nav__search').forEach(function (form) {
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      const input = form.querySelector('input');
      const query = input.value.trim().toLowerCase();
      const oldNote = form.parentElement.querySelector('.search-note');
      if (oldNote) oldNote.remove();
      if (!query || !window.JANPATH_ARTICLES) return;

      const match = Object.values(window.JANPATH_ARTICLES).find(function (article) {
        const haystack = [article.title, article.dek, article.section].concat(article.tags || []).join(' ').toLowerCase();
        return haystack.indexOf(query) !== -1;
      });

      if (match) {
        window.location.href = 'article.html?id=' + match.id;
        return;
      }

      const note = document.createElement('p');
      note.className = 'search-note';
      note.setAttribute('role', 'status');
      note.textContent = 'कोई खबर नहीं मिली।';
      form.parentElement.appendChild(note);
    });
  });
})();
