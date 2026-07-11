(function () {
  "use strict";

  const root = document.documentElement;
  const body = document.body;
  const themeToggle = document.querySelector("[data-theme-toggle]");
  const menuToggle = document.querySelector("[data-menu-toggle]");
  const mobilePanel = document.querySelector("[data-mobile-panel]");
  const siteHeader = document.querySelector("[data-site-header]");

  function preferredTheme() {
    const stored = localStorage.getItem("cedre-theme");
    if (stored === "light" || stored === "dark") return stored;
    return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }

  function applyTheme(theme) {
    root.dataset.theme = theme;
    localStorage.setItem("cedre-theme", theme);
    if (themeToggle) {
      const nextTheme = theme === "dark" ? "clair" : "sombre";
      themeToggle.setAttribute("aria-label", `Activer le thème ${nextTheme}`);
      themeToggle.setAttribute("title", `Activer le thème ${nextTheme}`);
    }
  }

  applyTheme(root.dataset.theme || preferredTheme());

  themeToggle?.addEventListener("click", function () {
    applyTheme(root.dataset.theme === "dark" ? "light" : "dark");
  });

  function setMenu(open) {
    if (!menuToggle || !mobilePanel) return;
    const wasOpen = menuToggle.getAttribute("aria-expanded") === "true";
    menuToggle.setAttribute("aria-expanded", String(open));
    menuToggle.setAttribute("aria-label", open ? "Fermer le menu" : "Ouvrir le menu");
    mobilePanel.classList.toggle("is-open", open);
    mobilePanel.setAttribute("aria-hidden", String(!open));
    body.classList.toggle("menu-open", open);
    if (open) {
      requestAnimationFrame(function () {
        mobilePanel.querySelector("a")?.focus();
      });
    } else if (wasOpen && mobilePanel.contains(document.activeElement)) {
      menuToggle.focus();
    }
  }

  menuToggle?.addEventListener("click", function () {
    setMenu(menuToggle.getAttribute("aria-expanded") !== "true");
  });

  mobilePanel?.querySelectorAll("a").forEach(function (link) {
    link.addEventListener("click", function () {
      setMenu(false);
    });
  });

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape") setMenu(false);
  });

  const headerSentinel = document.querySelector("[data-header-sentinel]");
  if (siteHeader && headerSentinel && "IntersectionObserver" in window) {
    const headerObserver = new IntersectionObserver(function (entries) {
      siteHeader.classList.toggle("is-scrolled", !entries[0].isIntersecting);
    });
    headerObserver.observe(headerSentinel);
  }

  const revealElements = document.querySelectorAll(".reveal, .clip-reveal");
  if ("IntersectionObserver" in window && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    const revealObserver = new IntersectionObserver(function (entries, observer) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("is-visible");
        observer.unobserve(entry.target);
      });
    }, { rootMargin: "0px 0px -10% 0px", threshold: 0.08 });

    revealElements.forEach(function (element) {
      const rect = element.getBoundingClientRect();
      if (rect.top < window.innerHeight * 1.05 && rect.bottom > 0) {
        element.classList.add("is-visible");
      } else {
        revealObserver.observe(element);
      }
    });
  } else {
    revealElements.forEach(function (element) {
      element.classList.add("is-visible");
    });
  }

  document.querySelectorAll("[data-current-year]").forEach(function (element) {
    element.textContent = String(new Date().getFullYear());
  });

  document.querySelectorAll('input[type="date"]').forEach(function (input) {
    const now = new Date();
    const localDate = new Date(now.getTime() - now.getTimezoneOffset() * 60000).toISOString().split("T")[0];
    input.min = localDate;
  });

  function setError(form, name, message) {
    const field = form.elements.namedItem(name);
    const error = form.querySelector(`[data-error-for="${name}"]`);
    if (field) field.setAttribute("aria-invalid", message ? "true" : "false");
    if (error) error.textContent = message;
  }

  function value(form, name) {
    const field = form.elements.namedItem(name);
    return field ? field.value.trim() : "";
  }

  function openWhatsApp(message) {
    const url = `https://wa.me/243900222218?text=${encodeURIComponent(message)}`;
    const opened = window.open(url, "_blank", "noopener,noreferrer");
    if (!opened) window.location.href = url;
  }

  const reservationForm = document.querySelector("[data-reservation-form]");
  reservationForm?.addEventListener("submit", function (event) {
    event.preventDefault();
    const required = ["name", "phone", "date", "time", "guests"];
    let valid = true;

    required.forEach(function (name) {
      const missing = !value(reservationForm, name);
      setError(reservationForm, name, missing ? "Ce champ est requis." : "");
      if (missing) valid = false;
    });

    const guests = Number(value(reservationForm, "guests"));
    if (value(reservationForm, "guests") && (!Number.isFinite(guests) || guests < 1)) {
      setError(reservationForm, "guests", "Indiquez au moins une personne.");
      valid = false;
    }

    const phone = value(reservationForm, "phone");
    if (phone && phone.replace(/\D/g, "").length < 8) {
      setError(reservationForm, "phone", "Vérifiez le numéro de téléphone.");
      valid = false;
    }

    const status = reservationForm.querySelector("[data-form-status]");
    if (!valid) {
      if (status) status.textContent = "Vérifiez les champs signalés avant de continuer.";
      reservationForm.querySelector('[aria-invalid="true"]')?.focus();
      return;
    }

    const message = [
      "Bonjour Le Cèdre, je souhaite demander une réservation.",
      `Nom : ${value(reservationForm, "name")}`,
      `Téléphone : ${phone}`,
      `Date : ${value(reservationForm, "date")}`,
      `Heure souhaitée : ${value(reservationForm, "time")}`,
      `Nombre de personnes : ${value(reservationForm, "guests")}`,
      value(reservationForm, "occasion") ? `Occasion : ${value(reservationForm, "occasion")}` : "",
      value(reservationForm, "message") ? `Message : ${value(reservationForm, "message")}` : "",
      "Merci de me confirmer la disponibilité."
    ].filter(Boolean).join("\n");

    if (status) status.textContent = "Votre demande est prête. WhatsApp va s'ouvrir pour confirmation.";
    openWhatsApp(message);
  });

  reservationForm?.querySelectorAll("input, select, textarea").forEach(function (field) {
    field.addEventListener("input", function () {
      if (field.name) setError(reservationForm, field.name, "");
    });
  });

  const contactForm = document.querySelector("[data-contact-form]");
  contactForm?.addEventListener("submit", function (event) {
    event.preventDefault();
    const required = ["contact_name", "contact_phone", "contact_subject", "contact_message"];
    let valid = true;

    required.forEach(function (name) {
      const missing = !value(contactForm, name);
      setError(contactForm, name, missing ? "Ce champ est requis." : "");
      if (missing) valid = false;
    });

    const status = contactForm.querySelector("[data-form-status]");
    if (!valid) {
      if (status) status.textContent = "Complétez les champs signalés avant de continuer.";
      contactForm.querySelector('[aria-invalid="true"]')?.focus();
      return;
    }

    const message = [
      "Bonjour Le Cèdre, je souhaite vous contacter.",
      `Nom : ${value(contactForm, "contact_name")}`,
      `Téléphone : ${value(contactForm, "contact_phone")}`,
      `Sujet : ${value(contactForm, "contact_subject")}`,
      `Message : ${value(contactForm, "contact_message")}`
    ].join("\n");

    if (status) status.textContent = "Votre message est prêt. WhatsApp va s'ouvrir pour l'envoyer.";
    openWhatsApp(message);
  });

  contactForm?.querySelectorAll("input, select, textarea").forEach(function (field) {
    field.addEventListener("input", function () {
      if (field.name) setError(contactForm, field.name, "");
    });
    field.addEventListener("change", function () {
      if (field.name) setError(contactForm, field.name, "");
    });
  });
})();
