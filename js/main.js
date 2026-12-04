/* Górska Zatoka — skrypty (czysty JavaScript, bez bibliotek) */
(function () {
  "use strict";
  var root = document.documentElement;

  /* --- menu mobilne --- */
  var burger = document.querySelector(".burger");
  if (burger) {
    burger.addEventListener("click", function () {
      var open = root.classList.toggle("nav-open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
      document.body.style.overflow = open ? "hidden" : "";
    });
    document.querySelectorAll(".menu a").forEach(function (a) {
      a.addEventListener("click", function () {
        root.classList.remove("nav-open");
        document.body.style.overflow = "";
      });
    });
  }

  /* --- przyklejony nagłówek po przewinięciu --- */
  var header = document.querySelector(".site-header");
  var hero = document.querySelector(".hero, .page-hero");
  if (header && hero) {
    var onScroll = function () {
      var past = window.scrollY > hero.offsetHeight - 90;
      header.classList.toggle("is-solid", past);
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* --- zmieniające się zdjęcia w hero --- */
  var slides = document.querySelectorAll(".hero-bg img");
  if (slides.length > 1 && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
    var i = 0;
    setInterval(function () {
      slides[i].classList.remove("is-active");
      i = (i + 1) % slides.length;
      slides[i].classList.add("is-active");
    }, 6500);
  }

  /* --- pojawianie się sekcji --- */
  var rev = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    rev.forEach(function (el) { io.observe(el); });
  } else {
    rev.forEach(function (el) { el.classList.add("in"); });
  }

  /* --- galeria --- */
  var grid = document.getElementById("galeria");
  if (grid && window.GALERIA) {
    var base = grid.getAttribute("data-base") || "";
    grid.innerHTML = window.GALERIA.map(function (z, n) {
      return '<a href="' + base + 'img/' + z.plik + '" data-kat="' + z.kat + '" data-i="' + n + '">' +
        '<img src="' + base + 'img/thumbs/' + z.plik + '" alt="' + z.opis + '" loading="lazy"></a>';
    }).join("");

    var buttons = document.querySelectorAll(".filters button");
    buttons.forEach(function (b) {
      b.addEventListener("click", function () {
        var k = b.getAttribute("data-kat");
        buttons.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        grid.querySelectorAll("a").forEach(function (a) {
          a.hidden = !(k === "wszystkie" || a.getAttribute("data-kat") === k);
        });
      });
    });
  }

  /* --- lightbox (galeria + każde zdjęcie z atrybutem data-lightbox) --- */
  var lb = document.querySelector(".lightbox");
  if (lb) {
    var lbImg = lb.querySelector("img");
    var lbCap = lb.querySelector("figcaption");
    var list = [], cur = 0;

    var collect = function (clicked) {
      var scope = clicked.closest("#galeria");
      var nodes = scope
        ? Array.prototype.filter.call(scope.querySelectorAll("a"), function (a) { return !a.hidden; })
        : Array.prototype.slice.call(document.querySelectorAll("[data-lightbox]"));
      list = nodes.map(function (a) {
        var im = a.querySelector("img");
        return { src: a.getAttribute("href"), alt: im ? im.alt : "" };
      });
      cur = nodes.indexOf(clicked);
    };
    var show = function () {
      var it = list[cur];
      lbImg.src = it.src; lbImg.alt = it.alt; lbCap.textContent = it.alt;
    };
    var open = function () { lb.classList.add("open"); document.body.style.overflow = "hidden"; show(); lb.querySelector(".lb-close").focus(); };
    var close = function () { lb.classList.remove("open"); document.body.style.overflow = ""; lbImg.src = ""; };
    var step = function (d) { cur = (cur + d + list.length) % list.length; show(); };

    document.addEventListener("click", function (e) {
      var a = e.target.closest("#galeria a, [data-lightbox]");
      if (!a) return;
      e.preventDefault(); collect(a); open();
    });
    lb.querySelector(".lb-close").addEventListener("click", close);
    lb.querySelector(".lb-prev").addEventListener("click", function () { step(-1); });
    lb.querySelector(".lb-next").addEventListener("click", function () { step(1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) close(); });
    document.addEventListener("keydown", function (e) {
      if (!lb.classList.contains("open")) return;
      if (e.key === "Escape") close();
      if (e.key === "ArrowLeft") step(-1);
      if (e.key === "ArrowRight") step(1);
    });
    var sx = null;
    lb.addEventListener("touchstart", function (e) { sx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener("touchend", function (e) {
      if (sx === null) return;
      var dx = e.changedTouches[0].clientX - sx;
      if (Math.abs(dx) > 50) step(dx < 0 ? 1 : -1);
      sx = null;
    });
  }

  /* --- formularz zapytania: składa wiadomość i otwiera program pocztowy --- */
  var form = document.getElementById("zapytanie");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var f = form.elements;
      var body = [
        "Dzień dobry,",
        "",
        "chciał(a)bym zapytać o dostępność domku w Górskiej Zatoce.",
        "",
        "Imię i nazwisko: " + f.imie.value,
        "Telefon: " + (f.telefon.value || "-"),
        "E-mail: " + f.email.value,
        "Przyjazd: " + (f.przyjazd.value || "-"),
        "Wyjazd: " + (f.wyjazd.value || "-"),
        "Liczba osób: " + (f.osoby.value || "-"),
        "Domek: " + f.domek.value,
        "",
        f.wiadomosc.value
      ].join("\n");
      var subject = "Zapytanie o pobyt" + (f.przyjazd.value ? " od " + f.przyjazd.value : "");
      window.location.href = "mailto:" + form.getAttribute("data-mail") +
        "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
    });
  }

  /* --- rok w stopce --- */
  var y = document.getElementById("rok");
  if (y) y.textContent = new Date().getFullYear();
})();
