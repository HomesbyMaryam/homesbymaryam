(function () {
  // Sticky header — toggle over-hero state on scroll.
  const header = document.querySelector(".site-header");
  if (header && header.dataset.transparent === "true") {
    const onScroll = () => {
      if (window.scrollY > 80) header.classList.remove("is-over-hero");
      else header.classList.add("is-over-hero");
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  // Mobile nav drawer.
  const toggle = document.querySelector(".nav-toggle");
  const drawer = document.getElementById("nav-drawer");
  const backdrop = document.querySelector("[data-nav-backdrop]");
  if (toggle && drawer) {
    const setOpen = (open, returnFocus) => {
      drawer.classList.toggle("is-open", open);
      if (backdrop) backdrop.classList.toggle("is-open", open);
      document.body.classList.toggle("nav-open", open);
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
      drawer.setAttribute("aria-hidden", String(!open));
      if (open) {
        const first = drawer.querySelector("a");
        if (first) first.focus({ preventScroll: true });
      } else if (returnFocus) {
        toggle.focus();
      }
    };
    const isOpen = () => drawer.classList.contains("is-open");

    toggle.addEventListener("click", () => setOpen(!isOpen(), true));
    if (backdrop) backdrop.addEventListener("click", () => setOpen(false, true));
    drawer.addEventListener("click", (e) => {
      if (e.target.closest("a")) setOpen(false, false);
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && isOpen()) setOpen(false, true);
    });
    // Leaving the mobile layout while open would otherwise leave scroll locked.
    window.matchMedia("(min-width: 961px)").addEventListener("change", (e) => {
      if (e.matches && isOpen()) setOpen(false, false);
    });
  }

  // Listings filter.
  const grid = document.querySelector("[data-listings-grid]");
  if (grid) {
    const chips = document.querySelectorAll("[data-filter]");
    chips.forEach((c) => {
      c.addEventListener("click", () => {
        chips.forEach((x) => x.classList.remove("is-active"));
        c.classList.add("is-active");
        const f = c.dataset.filter;
        grid.querySelectorAll("[data-region]").forEach((card) => {
          card.style.display = f === "All" || card.dataset.region === f ? "" : "none";
        });
      });
    });
  }

  // Journal category filter.
  const journal = document.querySelector("[data-journal-grid]");
  if (journal) {
    const chips = document.querySelectorAll("[data-cat]");
    chips.forEach((c) => {
      c.addEventListener("click", () => {
        chips.forEach((x) => x.classList.remove("is-active"));
        c.classList.add("is-active");
        const f = c.dataset.cat;
        journal.querySelectorAll("[data-post-cat]").forEach((card) => {
          card.style.display = f === "All" || card.dataset.postCat === f ? "" : "none";
        });
      });
    });
  }
})();
