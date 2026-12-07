// Idioma: ?lang=en|es en la dirección > elección guardada > idioma del navegador
(function () {
  var boton = document.getElementById("lang");
  var textos = document.querySelectorAll("[data-en]");
  var html = document.querySelectorAll("[data-en-html]");
  var alts = document.querySelectorAll("[data-en-alt]");
  var labels = document.querySelectorAll("[data-en-label]");
  textos.forEach(function (el) { el.dataset.es = el.textContent; });
  html.forEach(function (el) { el.dataset.esHtml = el.innerHTML; });
  alts.forEach(function (el) { el.dataset.esAlt = el.alt; });
  labels.forEach(function (el) { el.dataset.esLabel = el.getAttribute("aria-label"); });

  var tituloEs = document.documentElement.dataset.titleEs || "Julián Graña · Portfolio";
  var tituloEn = document.documentElement.dataset.titleEn || "Julián Graña · Portfolio (EN)";

  function aplicar(idioma) {
    var en = idioma === "en";
    document.documentElement.lang = idioma;
    textos.forEach(function (el) { el.textContent = en ? el.dataset.en : el.dataset.es; });
    html.forEach(function (el) { el.innerHTML = en ? el.dataset.enHtml : el.dataset.esHtml; });
    alts.forEach(function (el) { el.alt = en ? el.dataset.enAlt : el.dataset.esAlt; });
    labels.forEach(function (el) { el.setAttribute("aria-label", en ? el.dataset.enLabel : el.dataset.esLabel); });
    boton.textContent = en ? "ES" : "EN";
    document.title = en ? tituloEn : tituloEs;
    // Los enlaces entre páginas conservan el idioma elegido.
    document.querySelectorAll("[data-keep-lang]").forEach(function (a) {
      var href = a.getAttribute("href");
      var hash = "";
      var hashIdx = href.indexOf("#");
      if (hashIdx !== -1) {
        hash = href.slice(hashIdx);
        href = href.slice(0, hashIdx);
      }
      a.setAttribute("href", href.split("?")[0] + "?lang=" + idioma + hash);
    });
  }

  var pedido = new URLSearchParams(location.search).get("lang");
  var guardado = null;
  try { guardado = localStorage.getItem("idioma"); } catch (e) {}
  var inicial = (pedido === "en" || pedido === "es") ? pedido
    : guardado || ((navigator.language || "es").toLowerCase().startsWith("es") ? "es" : "en");
  aplicar(inicial);

  boton.addEventListener("click", function () {
    var nuevo = document.documentElement.lang === "en" ? "es" : "en";
    aplicar(nuevo);
    try { localStorage.setItem("idioma", nuevo); } catch (e) {}
  });
  var anio = document.getElementById("anio");
  if (anio) anio.textContent = new Date().getFullYear();
})();
