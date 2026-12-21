/* One job: the Arabic/English switch. Both languages are already in the HTML;
   this only decides which one is shown, and remembers the choice. */
(function () {
  var root = document.documentElement;
  var buttons = document.querySelectorAll("[data-set-lang]");

  var titles = {
    ar: root.getAttribute("data-title-ar") || document.title,
    en: root.getAttribute("data-title-en") || document.title
  };
  var descs = {
    ar: root.getAttribute("data-desc-ar") || "",
    en: root.getAttribute("data-desc-en") || ""
  };
  var descEl = document.querySelector('meta[name="description"]');

  function apply(lang) {
    root.setAttribute("data-lang", lang);
    root.setAttribute("lang", lang);
    root.setAttribute("dir", lang === "ar" ? "rtl" : "ltr");
    document.title = titles[lang];
    if (descEl && descs[lang]) descEl.setAttribute("content", descs[lang]);
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].setAttribute("aria-pressed", String(buttons[i].getAttribute("data-set-lang") === lang));
    }
    try { localStorage.setItem("lang", lang); } catch (e) {}
  }

  for (var i = 0; i < buttons.length; i++) {
    buttons[i].addEventListener("click", function () {
      apply(this.getAttribute("data-set-lang"));
    });
  }

  var saved = null;
  try { saved = localStorage.getItem("lang"); } catch (e) {}
  var asked = null;
  try { asked = new URLSearchParams(location.search).get("lang"); } catch (e) {}
  var wanted = asked || saved;
  if (wanted === "en" || wanted === "ar") apply(wanted);
})();
