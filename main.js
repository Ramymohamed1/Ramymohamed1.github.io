(function () {
  var root = document.documentElement;
  var buttons = document.querySelectorAll("[data-set-lang]");
  var titles = { ar: "رامي محمد — مطوّر ويب", en: "Ramy Mohamed — web developer" };

  function apply(lang) {
    root.setAttribute("data-lang", lang);
    root.setAttribute("lang", lang);
    root.setAttribute("dir", lang === "ar" ? "rtl" : "ltr");
    document.title = titles[lang];
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].setAttribute("aria-pressed", String(buttons[i].dataset.setLang === lang));
    }
    try { localStorage.setItem("lang", lang); } catch (e) {}
  }

  for (var i = 0; i < buttons.length; i++) {
    buttons[i].addEventListener("click", function () { apply(this.dataset.setLang); });
  }

  var saved = null;
  try { saved = localStorage.getItem("lang"); } catch (e) {}
  var wanted = new URLSearchParams(location.search).get("lang") || saved;
  if (wanted === "en" || wanted === "ar") apply(wanted);
})();
