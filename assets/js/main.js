(() => {
  const WA = "917861021958";
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];

  /* header state */
  const header = $(".header");
  const toTop = $(".to-top");
  const onScroll = () => {
    const y = window.scrollY;
    if (header && header.classList.contains("over")) header.classList.toggle("scrolled", y > 40);
    toTop && toTop.classList.toggle("on", y > 700);
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  toTop && toTop.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));

  /* mobile menu */
  const burger = $(".burger");
  burger && burger.addEventListener("click", () => {
    const open = document.body.classList.toggle("menu-open");
    burger.setAttribute("aria-expanded", open);
    if (open) header.classList.add("scrolled-menu");
  });
  $$(".mobile-nav a").forEach(a => a.addEventListener("click", () => document.body.classList.remove("menu-open")));

  /* reveal on scroll */
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
  }), { threshold: .12, rootMargin: "0px 0px -60px 0px" });
  $$(".rv").forEach(el => io.observe(el));

  /* counters */
  const cio = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    const el = e.target, end = +el.dataset.count, t0 = performance.now(), dur = 1800;
    const tick = t => {
      const p = Math.min(1, (t - t0) / dur), v = Math.round(end * (1 - Math.pow(1 - p, 4)));
      el.textContent = v.toLocaleString("en-IN");
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
    cio.unobserve(el);
  }), { threshold: .5 });
  $$("[data-count]").forEach(el => cio.observe(el));

  /* word-by-word statement highlight */
  $$(".statement").forEach(st => {
    const walk = node => {
      [...node.childNodes].forEach(n => {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(w => {
            if (!w.trim()) { frag.appendChild(document.createTextNode(w)); return; }
            const s = document.createElement("span");
            s.className = "w" + (node.classList && node.classList.contains("g") ? " g" : "");
            s.textContent = w; frag.appendChild(s);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1) walk(n);
      });
    };
    walk(st);
    const words = $$(".w", st);
    const upd = () => {
      const r = st.getBoundingClientRect(), vh = innerHeight;
      const p = Math.min(1, Math.max(0, (vh * .85 - r.top) / (r.height + vh * .35)));
      const n = Math.round(p * words.length);
      words.forEach((w, i) => w.classList.toggle("on", i < n));
    };
    window.addEventListener("scroll", upd, { passive: true }); upd();
  });

  /* services interactive list */
  const items = $$(".svc-item"), imgs = $$(".svc-panel img");
  const pTag = $(".svc-panel .tag"), pTitle = $(".svc-panel h3"), pText = $(".svc-panel p");
  const setSvc = i => {
    items.forEach((it, j) => it.classList.toggle("on", i === j));
    imgs.forEach((im, j) => im.classList.toggle("on", i === j));
    const it = items[i];
    if (pTitle) { pTag.textContent = it.dataset.tag; pTitle.textContent = $("h3", it).textContent; pText.textContent = it.dataset.desc; }
    const lm = $(".svc-panel a.more"); if (lm && it.dataset.href) lm.href = it.dataset.href;
  };
  items.forEach((it, i) => { it.addEventListener("mouseenter", () => setSvc(i)); it.addEventListener("click", () => setSvc(i)); });

  /* testimonials */
  const qs = $$(".tst .q"); let qi = 0, qt;
  const showQ = i => { qi = (i + qs.length) % qs.length; qs.forEach((q, j) => q.classList.toggle("on", j === qi)); const c = $(".tst-ctrl .count"); c && (c.textContent = String(qi + 1).padStart(2, "0") + " / " + String(qs.length).padStart(2, "0")); };
  const auto = () => { clearInterval(qt); qt = setInterval(() => showQ(qi + 1), 6500); };
  if (qs.length) {
    showQ(0); auto();
    $(".tst-prev").addEventListener("click", () => { showQ(qi - 1); auto(); });
    $(".tst-next").addEventListener("click", () => { showQ(qi + 1); auto(); });
  }

  /* services page — scrollspy */
  const links = $$(".svc-nav a[href^='#']");
  if (links.length) {
    const spy = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) links.forEach(l => l.classList.toggle("on", l.getAttribute("href") === "#" + e.target.id));
    }), { rootMargin: "-40% 0px -55% 0px" });
    $$(".svc-block, .cat").forEach(b => spy.observe(b));
  }

  /* job filters */
  $$(".filters button").forEach(b => b.addEventListener("click", () => {
    $$(".filters button").forEach(x => x.classList.toggle("on", x === b));
    const f = b.dataset.f;
    $$(".job").forEach(j => j.style.display = (f === "all" || j.dataset.cat === f) ? "" : "none");
  }));
  /* apply buttons prefill the role */
  $$("[data-apply]").forEach(b => b.addEventListener("click", () => {
    const sel = $("#c-role"); if (sel) sel.value = b.dataset.apply;
  }));

  /* forms -> WhatsApp */
  $$("form[data-wa]").forEach(f => f.addEventListener("submit", e => {
    e.preventDefault();
    const data = new FormData(f), lines = [f.dataset.wa];
    for (const [k, v] of data) if (String(v).trim()) lines.push(`*${k}:* ${v}`);
    window.open(`https://wa.me/${f.dataset.number || WA}?text=${encodeURIComponent(lines.join("\n"))}`, "_blank", "noopener");
    const ok = $(".form-ok", f); ok && ok.classList.add("on");
    f.reset();
  }));

  /* peek WhatsApp bubble once */
  const wf = $(".wa-float");
  if (wf) { setTimeout(() => wf.classList.add("peek"), 3500); setTimeout(() => wf.classList.remove("peek"), 9000); }


  /* services modal */
  const modal = $("#svc-modal");
  if (modal) {
    const body = $(".modal-body", modal);
    let last = null;
    const open = (id, push = true) => {
      const t = document.getElementById("m-" + id);
      if (!t) return false;
      last = document.activeElement;
      body.innerHTML = ""; body.appendChild(t.content.cloneNode(true));
      $(".modal-card", modal).scrollTop = 0;
      modal.classList.add("on"); modal.setAttribute("aria-hidden", "false");
      document.body.classList.add("modal-open");
      if (push) history.replaceState(null, "", "#" + id);
      setTimeout(() => $(".modal-x", modal).focus(), 50);
      return true;
    };
    const close = () => {
      modal.classList.remove("on"); modal.setAttribute("aria-hidden", "true");
      document.body.classList.remove("modal-open");
      history.replaceState(null, "", location.pathname);
      last && last.focus && last.focus();
    };
    $$("[data-modal]").forEach(c => c.addEventListener("click", e => { e.preventDefault(); open(c.id); }));
    $$("[data-close]", modal).forEach(b => b.addEventListener("click", close));
    document.addEventListener("keydown", e => { if (e.key === "Escape" && modal.classList.contains("on")) close(); });
    body.addEventListener("click", e => { if (e.target.closest("a")) setTimeout(close, 50); });
    const fromHash = () => {
      const id = decodeURIComponent(location.hash.slice(1));
      if (!id) return;
      const card = document.getElementById(id);
      if (card && card.matches("[data-modal]")) {
        card.scrollIntoView({ block: "center" });
        card.classList.add("flash"); setTimeout(() => card.classList.remove("flash"), 1600);
        open(id, false);
      }
    };
    window.addEventListener("hashchange", fromHash);
    fromHash();
  }

  /* custom cursor */
  if (matchMedia("(pointer:fine)").matches) {
    const ring = $(".cur-ring"), dot = $(".cur-dot");
    if (ring && dot) {
      let mx = -100, my = -100, rx = -100, ry = -100;
      document.addEventListener("mousemove", e => {
        mx = e.clientX; my = e.clientY;
        dot.style.transform = `translate(${mx}px,${my}px)`;
        document.body.classList.add("cur-on");
        const t = e.target;
        document.body.classList.toggle("cur-hover", !!t.closest("a,button,summary,label,select,input,textarea,[data-modal],.svc-item"));
        document.body.classList.toggle("cur-dark", !!t.closest(".hero,.footer,.cta,.dark,.modal-bg,.tst"));
      });
      document.addEventListener("mouseleave", () => document.body.classList.remove("cur-on"));
      const loop = () => { rx += (mx - rx) * .2; ry += (my - ry) * .2; ring.style.transform = `translate(${rx}px,${ry}px)`; requestAnimationFrame(loop); };
      loop();
    }
  }

  const y = $("#yr"); y && (y.textContent = new Date().getFullYear());
})();
