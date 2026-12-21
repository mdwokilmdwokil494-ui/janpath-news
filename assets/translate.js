(function(){
  var LANGS=[["en","English"],["hi","Hindi"],["ar","Arabic"],["ur","Urdu"],["bn","Bengali"],["ta","Tamil"],["te","Telugu"],["mr","Marathi"],["gu","Gujarati"],["pa","Punjabi"],["ne","Nepali"],["es","Spanish"],["fr","French"],["de","German"],["pt","Portuguese"],["ru","Russian"],["id","Indonesian"],["tr","Turkish"],["zh-CN","Chinese"],["ja","Japanese"],["ko","Korean"]];
  var css='.jp-tr{position:fixed;left:12px;bottom:12px;z-index:9999;font-family:system-ui,sans-serif}'+
  '.jp-tr button{display:flex;align-items:center;gap:6px;background:#1a1a2e;color:#fff;border:0;border-radius:999px;padding:10px 14px;font-size:14px;cursor:pointer;box-shadow:0 2px 10px rgba(0,0,0,.3);min-height:44px}'+
  '.jp-tr select{display:none;margin-top:8px;max-width:70vw;font-size:16px;padding:8px;border-radius:8px;border:1px solid #999;background:#fff;color:#111}'+
  '.jp-tr.open select{display:block}'+
  '#google_translate_element{display:none}body{top:0!important}.skiptranslate iframe,.goog-te-banner-frame{display:none!important}.goog-tooltip,.goog-text-highlight{box-shadow:none!important;background:none!important}';
  var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
  function setCookie(l){var v=l==='en'?'':'/en/'+l;var h=location.hostname;
    document.cookie='googtrans='+v+';path=/;'+(l==='en'?'expires=Thu, 01 Jan 1970 00:00:00 GMT;':'');
    document.cookie='googtrans='+v+';path=/;domain='+h+';'+(l==='en'?'expires=Thu, 01 Jan 1970 00:00:00 GMT;':'');}
  function cur(){var m=document.cookie.match(/googtrans=\/en\/([^;]+)/);return m?m[1]:'en';}
  var w=document.createElement('div');w.className='jp-tr';
  var b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Translate this page');b.innerHTML='<span aria-hidden="true">&#127760;</span><span>Translate</span>';
  var s=document.createElement('select');s.setAttribute('aria-label','Choose language');
  LANGS.forEach(function(l){var o=document.createElement('option');o.value=l[0];o.textContent=l[1];s.appendChild(o);});
  s.value=cur();
  b.onclick=function(){w.classList.toggle('open');};
  s.onchange=function(){setCookie(s.value);location.reload();};
  w.appendChild(b);w.appendChild(s);
  var g=document.createElement('div');g.id='google_translate_element';
  document.addEventListener('DOMContentLoaded',function(){document.body.appendChild(w);document.body.appendChild(g);
    if(cur()!=='en'){window.googleTranslateElementInit=function(){new google.translate.TranslateElement({pageLanguage:'en',autoDisplay:false},'google_translate_element');};
      var sc=document.createElement('script');sc.src='https://translate.google.com/translate_a/element.js?cb=googleTranslateElementInit';document.body.appendChild(sc);}
  });
})();

;(function(){var l=document.createElement('link');l.id='janpath-fonts';l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family=Mukta:wght@300;400;500;600;700&family=Noto+Serif+Devanagari:wght@400;500;600;700;800&display=swap';document.head.appendChild(l);})();
