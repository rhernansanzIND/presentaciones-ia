/* ============================================================
   deck.js — Navegador de slides minimalista (sin dependencias)
   ------------------------------------------------------------
   Funciones:
   - Una slide visible a la vez (.is-active)
   - Teclado: → / Espacio / ↓ avanzan · ← / ↑ retroceden
              Home / End saltan al principio / final
              f = pantalla completa · o = vista general
   - Fragmentos: elementos con class="fragment" se revelan por pasos
   - Sincroniza el nº de slide con el hash de la URL (#5)
   - Contador "actual / total"
   - Clic en la mitad derecha avanza, en la izquierda retrocede
   ============================================================ */
(function () {
  "use strict";

  const slides = Array.from(document.querySelectorAll(".slide"));
  const counterCurrent = document.querySelector(".slide-counter .current");
  const counterTotal = document.querySelector(".slide-counter .total");
  if (!slides.length) return;

  let current = 0; // índice de slide
  let step = 0;    // fragmento actual dentro de la slide

  function fragmentsOf(i) {
    return Array.from(slides[i].querySelectorAll(".fragment"));
  }

  function render() {
    slides.forEach((s, i) => s.classList.toggle("is-active", i === current));

    const frags = fragmentsOf(current);
    frags.forEach((f, idx) => f.classList.toggle("is-visible", idx < step));

    if (counterCurrent) counterCurrent.textContent = String(current + 1);
    if (counterTotal) counterTotal.textContent = String(slides.length);

    const hash = "#" + (current + 1);
    if (location.hash !== hash) history.replaceState(null, "", hash);
  }

  function goTo(i, opts) {
    current = Math.max(0, Math.min(slides.length - 1, i));
    // al entrar en una slide: por defecto sin fragmentos revelados;
    // si venimos hacia atrás, mostramos todos
    step = opts && opts.end ? fragmentsOf(current).length : 0;
    render();
  }

  function next() {
    const frags = fragmentsOf(current);
    if (step < frags.length) {
      step++;
      render();
    } else if (current < slides.length - 1) {
      goTo(current + 1);
    }
  }

  function prev() {
    if (step > 0) {
      step--;
      render();
    } else if (current > 0) {
      goTo(current - 1, { end: true });
    }
  }

  /* ---------- Teclado ---------- */
  document.addEventListener("keydown", (e) => {
    if (document.body.classList.contains("overview")) {
      if (e.key === "o" || e.key === "Escape") { toggleOverview(); e.preventDefault(); }
      return;
    }
    switch (e.key) {
      case "ArrowRight":
      case "ArrowDown":
      case " ":
      case "PageDown":
        next(); e.preventDefault(); break;
      case "ArrowLeft":
      case "ArrowUp":
      case "PageUp":
        prev(); e.preventDefault(); break;
      case "Home": goTo(0); e.preventDefault(); break;
      case "End": goTo(slides.length - 1, { end: true }); e.preventDefault(); break;
      case "f":
        if (document.fullscreenElement) document.exitFullscreen();
        else document.documentElement.requestFullscreen();
        break;
      case "o": toggleOverview(); e.preventDefault(); break;
    }
  });

  /* ---------- Clic para navegar ---------- */
  document.addEventListener("click", (e) => {
    if (document.body.classList.contains("overview")) return;
    if (e.target.closest("a, button, pre, input, textarea")) return;
    if (e.clientX > window.innerWidth / 2) next();
    else prev();
  });

  /* ---------- Vista general (overview) ---------- */
  let gridWrap = null;
  function toggleOverview() {
    const on = document.body.classList.toggle("overview");
    if (on) {
      gridWrap = document.createElement("div");
      gridWrap.className = "deck-grid";
      slides.forEach((s) => gridWrap.appendChild(s));
      document.body.appendChild(gridWrap);
      slides.forEach((s, i) => {
        s.classList.add("is-active");
        s.onclick = () => { toggleOverview(); goTo(i); };
      });
    } else if (gridWrap) {
      slides.forEach((s) => { s.onclick = null; document.body.appendChild(s); });
      gridWrap.remove();
      gridWrap = null;
      render();
    }
  }

  /* ---------- Navegación por hash (enlaces directos #5) ---------- */
  window.addEventListener("hashchange", () => {
    const n = parseInt((location.hash || "").replace("#", ""), 10);
    if (Number.isFinite(n) && n - 1 !== current) goTo(n - 1);
  });

  /* ---------- Arranque: respeta el hash de la URL ---------- */
  const fromHash = parseInt((location.hash || "").replace("#", ""), 10);
  current = Number.isFinite(fromHash) ? Math.min(Math.max(fromHash - 1, 0), slides.length - 1) : 0;
  render();
})();
