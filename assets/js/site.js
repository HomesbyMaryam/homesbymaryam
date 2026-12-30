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

  // Journal category filter. The active category is mirrored in the URL
  // hash (e.g. /journal/#buying-tips) so a filtered view can be linked.
  const journal = document.querySelector("[data-journal-grid]");
  if (journal) {
    const chips = document.querySelectorAll("[data-cat]");
    const empty = document.querySelector("[data-journal-empty]");
    const slug = (t) => t.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
    const apply = (chip) => {
      chips.forEach((x) => x.classList.toggle("is-active", x === chip));
      const f = chip.dataset.cat;
      let shown = 0;
      journal.querySelectorAll("[data-post-cat]").forEach((card) => {
        const match = f === "All" || card.dataset.postCat === f;
        card.style.display = match ? "" : "none";
        if (match) shown++;
      });
      if (empty) empty.hidden = shown > 0;
    };
    chips.forEach((c) => {
      c.addEventListener("click", () => {
        apply(c);
        const hash = c.dataset.cat === "All" ? "" : "#" + slug(c.dataset.cat);
        history.replaceState(null, "", location.pathname + location.search + hash);
      });
    });
    const initial = Array.from(chips).find((c) => "#" + slug(c.dataset.cat) === location.hash);
    if (initial) apply(initial);
  }
  // Home valuation form (Sell page). Posts to the endpoint in
  // _config.yml (forms.valuation_endpoint) and shows the result inline.
  // With no endpoint configured, it opens a prefilled email instead.
  const valuation = document.querySelector("[data-valuation-form]");
  if (valuation) {
    const input = valuation.querySelector('input[name="address"]');
    const button = valuation.querySelector('button[type="submit"]');
    const status = document.getElementById("valuation-status");
    const show = (msg, kind) => {
      status.textContent = msg;
      status.className = "form-status" + (kind ? " form-status--" + kind : "");
      status.hidden = false;
    };
    const done = () => {
      show("Thank you. Your valuation arrives within a few business days.", "success");
      valuation.reset();
      if (typeof window.gtag === "function") {
        window.gtag("event", "generate_lead", { form_name: "home_valuation" });
      }
    };
    input.addEventListener("input", () => input.removeAttribute("aria-invalid"));
    valuation.addEventListener("submit", (e) => {
      e.preventDefault();
      const address = input.value.trim();
      if (!address) {
        input.setAttribute("aria-invalid", "true");
        show("Please enter your home's address.", "error");
        input.focus();
        return;
      }
      const endpoint = valuation.getAttribute("action");
      if (!endpoint) {
        const to = valuation.dataset.mailto;
        const subject = encodeURIComponent("Home valuation request");
        const body = encodeURIComponent("Please prepare a market valuation for:\n\n" + address);
        window.location.href = "mailto:" + to + "?subject=" + subject + "&body=" + body;
        show("Your email app should open with your address filled in. Press send and I'll take it from there.", "success");
        return;
      }
      button.disabled = true;
      fetch(endpoint, {
        method: "POST",
        body: new FormData(valuation),
        headers: { Accept: "application/json" },
      })
        .then((r) => {
          if (!r.ok) throw new Error(r.status);
          done();
        })
        .catch(() => {
          show("Something went wrong sending your request. Please email " + valuation.dataset.mailto + " instead.", "error");
        })
        .finally(() => { button.disabled = false; });
    });
  }

  // Business & commercial enquiries: count which button was used, nothing else.
  document.querySelectorAll('[data-enquiry="business"]').forEach((a) => {
    a.addEventListener("click", () => {
      if (typeof window.gtag !== "function") return;
      const href = a.getAttribute("href");
      const type = href.startsWith("tel:") ? "phone" : href.startsWith("mailto:") ? "email" : "contact_page";
      window.gtag("event", "business_enquiry_click", { link_type: type });
    });
  });
})();
