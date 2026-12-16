(function () {
  const articles = window.JANPATH_ARTICLES || {};
  const all = Object.values(articles);
  const params = new URLSearchParams(window.location.search);
  const requested = params.get('id');
  const article = articles[requested] || articles.parliament;

  if (!article) return;

  const sectionAnchors = {
    'राजनीति': 'latest',
    'देश': 'latest',
    'अर्थ': 'economy',
    'तकनीक': 'tech',
    'खेल': 'sports',
    'संस्कृति': 'culture'
  };
  const anchor = sectionAnchors[article.section] || 'latest';

  document.title = article.title + ' — जनपथ';
  const description = document.querySelector('meta[name="description"]');
  if (description) description.setAttribute('content', article.dek);
  const ogTitle = document.querySelector('meta[property="og:title"]');
  if (ogTitle) ogTitle.setAttribute('content', article.title + ' — जनपथ');
  const ogDescription = document.querySelector('meta[property="og:description"]');
  if (ogDescription) ogDescription.setAttribute('content', article.dek);
  if (article.image) {
    const ogImage = document.querySelector('meta[property="og:image"]');
    if (ogImage) ogImage.setAttribute('content', article.image);
  }

  const breadcrumb = document.getElementById('breadcrumb');
  breadcrumb.textContent = '';
  const home = document.createElement('a');
  home.href = 'index.html';
  home.textContent = 'होम';
  const slashOne = document.createElement('span');
  slashOne.textContent = '/';
  const section = document.createElement('a');
  section.href = 'index.html#' + anchor;
  section.textContent = article.section;
  const slashTwo = document.createElement('span');
  slashTwo.textContent = '/';
  const current = document.createElement('span');
  current.textContent = 'खबर';
  breadcrumb.append(home, slashOne, section, slashTwo, current);

  document.getElementById('articleKicker').textContent = article.section;
  document.getElementById('articleTitle').textContent = article.title;
  document.getElementById('articleDek').textContent = article.dek;
  document.getElementById('authorName').textContent = article.author;
  document.getElementById('authorAvatar').textContent = article.author.trim().charAt(0) || 'ज';
  document.getElementById('articleMeta').innerHTML =
    '<span>' + article.date + '</span><span>' + article.time + '</span><span>' + article.read + '</span>';
  document.getElementById('articleBody').innerHTML = article.body;

  const tags = document.createElement('div');
  tags.className = 'article-tags';
  article.tags.forEach(function (tag) {
    const link = document.createElement('a');
    link.href = 'index.html#' + anchor;
    link.textContent = tag;
    tags.appendChild(link);
  });
  document.getElementById('articleBody').appendChild(tags);

  const figure = document.getElementById('articleFigure');
  if (article.image) {
    const image = document.getElementById('articleImage');
    image.src = article.image;
    image.alt = article.imageAlt || article.title;
    document.getElementById('articleCaption').textContent = article.imageCaption || '';
    figure.hidden = false;
  }

  const sideList = document.getElementById('sideList');
  const sideArticles = all.filter(function (item) { return item.id !== article.id && item.section === article.section; })
    .concat(all.filter(function (item) { return item.id !== article.id && item.section !== article.section; }))
    .slice(0, 5);

  sideArticles.forEach(function (item) {
    const li = document.createElement('li');
    const link = document.createElement('a');
    link.href = 'article.html?id=' + item.id;
    const h3 = document.createElement('h3');
    h3.textContent = item.title;
    link.appendChild(h3);
    li.appendChild(link);
    sideList.appendChild(li);
  });

  const relatedGrid = document.getElementById('relatedGrid');
  const related = all.filter(function (item) { return item.id !== article.id && item.section === article.section; })
    .concat(all.filter(function (item) { return item.id !== article.id && item.section !== article.section; }))
    .slice(0, 3);

  related.forEach(function (item) {
    const card = document.createElement('article');
    card.className = 'story-card story-card--text';
    const kicker = document.createElement('span');
    kicker.className = 'kicker';
    kicker.textContent = item.section;
    const link = document.createElement('a');
    link.href = 'article.html?id=' + item.id;
    const h3 = document.createElement('h3');
    h3.textContent = item.title;
    const meta = document.createElement('p');
    meta.className = 'meta';
    meta.innerHTML = '<span>' + item.author + '</span><span>' + item.read + '</span>';
    link.append(h3, meta);
    card.append(kicker, link);
    relatedGrid.appendChild(card);
  });

  const schema = document.createElement('script');
  schema.type = 'application/ld+json';
  schema.textContent = JSON.stringify({
    '@context': 'https://schema.org',
    '@type': 'NewsArticle',
    headline: article.title,
    description: article.dek,
    author: { '@type': 'Person', name: article.author },
    datePublished: '2026-12-16',
    articleSection: article.section,
    inLanguage: 'hi'
  });
  document.head.appendChild(schema);
})();
