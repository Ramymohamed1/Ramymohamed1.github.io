/* Two jobs: the Arabic/English switch, and building the work list from
   projects.js. No framework, no build step, no dependencies. */
(function () {
  var root = document.documentElement;

  /* ---------- language ---------- */
  var titles = { ar: "رامي محمد — مطوّر ويب", en: "Ramy Mohamed — web developer" };
  var buttons = document.querySelectorAll("[data-set-lang]");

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

  /* ---------- work list ---------- */
  var ARROW = '<svg class="arrow" viewBox="0 0 12 12" aria-hidden="true" focusable="false">' +
    '<path d="M3.6 8.4 8.4 3.6M4.7 3.6H8.4V7.3" fill="none" stroke="currentColor" ' +
    'stroke-width="1.4" stroke-linecap="square"/></svg>';

  function el(tag, cls) {
    var node = document.createElement(tag);
    if (cls) node.className = cls;
    return node;
  }

  function span(lang, text) {
    var node = el("span", lang);
    node.textContent = text;
    return node;
  }

  // A plain string becomes one text node; { ar, en } becomes the two spans the
  // language switch shows and hides.
  function pair(tag, cls, value) {
    var node = el(tag, cls);
    if (value && typeof value === "object") {
      node.appendChild(span("ar", value.ar));
      node.appendChild(span("en", value.en));
    } else if (value != null) {
      node.textContent = value;
    }
    return node;
  }

  function card(p, index) {
    var article = el("article", "proj");

    var side = el("div", "proj-side");
    var num = el("span", "idx");
    num.setAttribute("dir", "ltr");
    num.textContent = ("0" + (index + 1)).slice(-2);
    side.appendChild(num);
    side.appendChild(pair("span", "state" + (p.live ? " state-live" : ""), p.state));
    article.appendChild(side);

    var main = el("div", "proj-main");
    main.appendChild(pair("h3", "", p.name));
    main.appendChild(pair("p", "what", p.what));

    var hard = pair("p", "hard", p.hard);
    hard.insertBefore(pair("span", "label", { ar: "أصعب ما فيه", en: "The hard part" }), hard.firstChild);
    main.appendChild(hard);

    if (p.tech && p.tech.length) {
      var tech = el("p", "tech");
      for (var i = 0; i < p.tech.length; i++) {
        var chip = el("span", "t");
        chip.textContent = p.tech[i];
        tech.appendChild(chip);
      }
      main.appendChild(tech);
    }

    if (p.links && p.links.length) {
      var links = el("p", "links");
      for (var j = 0; j < p.links.length; j++) {
        var link = p.links[j];
        var a = el("a", "link");
        a.href = link.href;
        if (link.label && typeof link.label === "object") {
          a.appendChild(span("ar", link.label.ar));
          a.appendChild(span("en", link.label.en));
        } else {
          a.textContent = link.label || link.href;
        }
        a.insertAdjacentHTML("beforeend", ARROW);
        links.appendChild(a);
      }
      main.appendChild(links);
    }

    if (p.note) main.appendChild(pair("p", "nolink", p.note));

    article.appendChild(main);
    return article;
  }

  function render() {
    var list = document.getElementById("projects");
    if (!list) return;

    var all = window.PROJECTS || [];
    var shown = [];
    for (var i = 0; i < all.length; i++) {
      if (all[i].published !== false) shown.push(all[i]);
    }

    var count = document.getElementById("work-count");
    if (count) count.textContent = ("0" + shown.length).slice(-2);

    var frag = document.createDocumentFragment();
    for (var k = 0; k < shown.length; k++) frag.appendChild(card(shown[k], k));
    list.appendChild(frag);
  }

  render();
})();
