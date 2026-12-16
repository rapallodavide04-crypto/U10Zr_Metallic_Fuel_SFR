(function () {
  const params = new URLSearchParams(window.location.search);
  const isExportPdf = params.get("export") === "pdf";
  const isStatic = params.get("static") === "1";

  // Single-line slide toggle list: add/remove any slide data-slide-id to disable/re-enable non-destructively.
  // Available IDs: cover, mandate, pin-arch, fabrication, metallurgy, in-pile, fcci, cladding, legacy-db, mitigation, tradeoff, roadmap, glossary, references, closing
  const DISABLED_SLIDES = ["legacy-db"];

  // Quick-toggle flags for ambient glow & repeating micro-animations (flip any to false to disable)
  const AMBIENT_FX = {
    stageHalos: true,           // Theme-reactive background glow halos across slides
    slide1CorePulse: true,      // Slide 1 core glow breath + ripple ring
    slide1HexChargeCycle: true, // Slide 1 hex lattice gradual charge -> peak -> fast discharge cycle
    slide4PhaseWave: false,     // Slide 5 (metallurgy) temperature wave across phase nodes
    slide6StepWave: true,       // Slide 6 01 -> 02 -> 03 -> 04 badge pulse wave
    slide7Thermal: true,        // Slide 7 ~725 C eutectic thermal pulse
    slide8Emerald: true,        // Slide 8 HT9 window emerald pulse
    slide10MicroLoops: true,    // Slide 10 slow physics loops inside 4 micro-SVGs
    slide12BridgePulse: true,   // Slide 12 R&D Bridge traveling pulse
    slide15ClosingHalo: true    // Slide 15 subtle symmetric core halo
  };

  // Empty Speaker Notes scaffold (editable locally in drawer via 'N' or via content/speaker-notes.md)
  const DEFAULT_SLIDE_NOTES = {
    1: "", 2: "", 3: "", 4: "", 5: "", 6: "", 7: "",
    8: "", 9: "", 10: "", 11: "", 12: "", 13: "", 14: "", 15: ""
  };
  const NOTES_STORAGE_KEY = "u10zr_sfr_slide_notes_v1";

  if (isExportPdf) {
    document.documentElement.classList.add("export-pdf");
  }

  const viewport = document.querySelector(".deck-viewport");
  const stage = document.getElementById("deck-stage");
  if (!AMBIENT_FX.stageHalos) {
    if (viewport) viewport.classList.add("no-stage-halos");
    if (stage) stage.classList.add("no-stage-halos");
  }
  // Apply single-line slide toggle BEFORE indexing slides or returning in PDF mode
  const disabledSlideIds = new Set(DISABLED_SLIDES);
  document.querySelectorAll(".slide[data-slide-id]").forEach((el) => {
    if (disabledSlideIds.has(el.dataset.slideId)) {
      el.remove();
    }
  });
  document.querySelectorAll("[data-requires-slide]").forEach((el) => {
    if (disabledSlideIds.has(el.dataset.requiresSlide)) {
      el.remove();
    }
  });
  document.querySelectorAll("[data-exclude-slide]").forEach((el) => {
    if (!disabledSlideIds.has(el.dataset.excludeSlide)) {
      el.remove();
    }
  });
  document.querySelectorAll("[data-title-when-legacy]").forEach((el) => {
    if (!disabledSlideIds.has("legacy-db")) {
      el.textContent = el.dataset.titleWhenLegacy;
    }
  });

  const slides = Array.from(document.querySelectorAll(".slide"));
  const slideNumById = {};
  slides.forEach((slide, idx) => {
    const num = idx + 1;
    slide.dataset.slide = String(num);
    if (slide.dataset.slideId) {
      slideNumById[slide.dataset.slideId] = num;
    }
    const footerCounter = slide.querySelector(".slide-footer__right");
    if (footerCounter) {
      footerCounter.textContent = `Slide ${num} / ${slides.length}`;
    }
    const coverCounter = slide.querySelector(".cover-slide-counter");
    if (coverCounter) {
      coverCounter.textContent = `Slide ${num} / ${slides.length}`;
    }
  });

  // Synchronize References slide citation tooltips & return slide tags dynamically
  const refSlideNum = slideNumById["references"];
  document.querySelectorAll(".cite-chip[data-jump-ref]").forEach((chip) => {
    if (refSlideNum) {
      chip.setAttribute("title", `Go to Reference [${chip.dataset.jumpRef}] (Slide ${refSlideNum})`);
    } else {
      chip.removeAttribute("title");
    }
  });
  const padSlide2 = (n) => String(n).padStart(2, "0");
  document.querySelectorAll(".ref-slide-tag[data-slide-refs]").forEach((tag) => {
    const ids = (tag.dataset.slideRefs || "").split(",").map((s) => s.trim()).filter(Boolean);
    const activeNums = ids
      .map((id) => slideNumById[id])
      .filter((n) => typeof n === "number")
      .sort((a, b) => a - b);
    if (!activeNums.length) {
      tag.remove();
      return;
    }
    const first = activeNums[0];
    const last = activeNums[activeNums.length - 1];
    tag.dataset.jumpSlide = String(first);
    tag.setAttribute("title", `Jump to Slide ${first}`);
    tag.textContent = first === last ? `S${padSlide2(first)}` : `S${padSlide2(first)}\u2013${padSlide2(last)}`;
  });

  const shortcutOverviewLbl = document.getElementById("shortcut-overview-lbl");
  if (shortcutOverviewLbl) {
    shortcutOverviewLbl.textContent = `Toggle ${slides.length}-Slide Overview Grid`;
  }
  const shortcutAltKey = document.getElementById("shortcut-alt-key");
  if (shortcutAltKey) {
    shortcutAltKey.textContent = `Alt + 1..${slides.length}`;
  }

  const progressFill = document.getElementById("deck-progress-fill");

  const overviewModal = document.getElementById("deck-overview");
  const overviewGrid = document.getElementById("deck-overview-grid");
  const lightboxModal = document.getElementById("deck-lightbox");
  const lightboxStage = document.getElementById("lightbox-stage");
  const lightboxCaption = document.getElementById("lightbox-caption");
  const lightboxClose = document.getElementById("lightbox-close");
  const shortcutsModal = document.getElementById("deck-shortcuts");
  const notesPanel = document.getElementById("deck-notes");
  const notesSlideLbl = document.getElementById("deck-notes-slide-lbl");
  const notesInput = document.getElementById("deck-notes-input");
  const notesClose = document.getElementById("deck-notes-close");
  const timerEl = document.getElementById("deck-timer");
  const toastEl = document.getElementById("deck-toast");
  const laserDot = document.getElementById("deck-laser");

  const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let stepBuildEnabled = !isExportPdf && !isStatic && !prefersReducedMotion;
  let currentSlideIndex = 0;
  let currentSlideSteps = [];
  let currentStepIdx = 0;
  let activeTimeline = null;
  let activeStepTimelines = [];
  let ambientTween = null;

  function clearStepTimelines(snapToComplete) {
    activeStepTimelines.forEach((t) => {
      if (snapToComplete) t.progress(1);
      t.kill();
    });
    activeStepTimelines = [];
  }
  let leavingTween = null;
  let toastTimer = null;
  let isLaserActive = false;

  // Graceful fallback for missing images
  document.querySelectorAll("img[data-fallback]").forEach((img) => {
    const markMissing = () => {
      const container = img.closest(".figure-card__stage, .slide-footer__logo, .cover-backdrop, .cover-logo");
      if (container) container.classList.add("is-missing");
    };
    img.addEventListener("error", markMissing);
    if (img.complete && img.naturalWidth === 0) {
      markMissing();
    }
  });

  function finalizeStaticVisuals() {
    document.querySelectorAll("[data-step].is-step-hidden").forEach((el) => el.classList.remove("is-step-hidden"));
    document.querySelectorAll('.slide[data-slide-id="in-pile"] .figure-card').forEach((card) => {
      card.classList.remove("is-s06-compact", "is-s06-expanding");
      if (window.gsap) window.gsap.set(card, { clearProps: "height,alignSelf" });
    });
    document.querySelectorAll('.slide[data-slide-id="in-pile"] .fig-legend-list').forEach((list) => {
      if (window.gsap) window.gsap.set(list, { clearProps: "height,marginTop,overflow,opacity" });
    });
    document.querySelectorAll('.slide[data-slide-id="in-pile"] .fig-legend-row').forEach((row) => {
      if (window.gsap) window.gsap.set(row, { clearProps: "opacity,transform,clipPath" });
    });
    document.querySelectorAll(".prop-compare-svg .bar-fill").forEach((bar) => {
      if (bar.dataset.targetWidth) {
        bar.setAttribute("width", bar.dataset.targetWidth);
      }
      if (window.gsap) window.gsap.set(bar, { clearProps: "transform" });
    });
    const s08Clip = document.querySelector("#s08-plotRevealClip rect");
    if (s08Clip) s08Clip.setAttribute("width", "485");
    const s10Clip = document.querySelector("#s10-odsClip rect");
    if (s10Clip) s10Clip.setAttribute("width", "380");
    document.querySelectorAll(".s08-callout").forEach((c) => {
      c.style.opacity = "1";
      if (window.gsap) window.gsap.set(c, { clearProps: "opacity,transform" });
    });
    document.querySelectorAll(".slide-header__trace").forEach((tr) => {
      if (window.gsap) window.gsap.set(tr, { scaleX: 1, opacity: 0.25 });
      else {
        tr.style.transform = "scaleX(1)";
        tr.style.opacity = "0.25";
      }
    });
  }

  if (isExportPdf) {
    slides.forEach((s) => s.classList.add("is-active"));
    finalizeStaticVisuals();
    return;
  }

  document.querySelectorAll(".slide-header").forEach((hdr) => {
    if (!hdr.querySelector(".slide-header__trace")) {
      const trace = document.createElement("span");
      trace.className = "slide-header__trace";
      trace.setAttribute("aria-hidden", "true");
      hdr.appendChild(trace);
    }
  });

  const fsMediaQuery = window.matchMedia("(display-mode: fullscreen)");
  const stageGlowEl = document.querySelector(".stage-ambient-glow");
  const deckProgressEl = document.querySelector(".deck-progress");

  function scaleStage() {
    if (!stage) return;
    const vw = (viewport && viewport.clientWidth) || document.documentElement.clientWidth || window.innerWidth;
    const vh = (viewport && viewport.clientHeight) || document.documentElement.clientHeight || window.innerHeight;
    stage.style.transform = `scale(${Math.min(vw / 1280, vh / 720)})`;
  }

  function syncFullscreenState() {
    const isFs = Boolean(
      document.fullscreenElement ||
      document.webkitFullscreenElement ||
      fsMediaQuery.matches
    );
    document.documentElement.classList.toggle("is-fullscreen", isFs);
    if (viewport) viewport.classList.toggle("is-fullscreen", isFs);
    if (stage && viewport) {
      const host = isFs ? stage : viewport;
      if (deckProgressEl && deckProgressEl.parentElement !== host) {
        host.insertBefore(deckProgressEl, host.firstChild);
      }
      if (stageGlowEl && stageGlowEl.parentElement !== host) {
        host.insertBefore(stageGlowEl, host.firstChild);
      }
    }
    scaleStage();
  }

  function showToast(msg) {
    if (!toastEl) return;
    toastEl.textContent = msg;
    toastEl.classList.add("is-visible");
    toastEl.setAttribute("aria-hidden", "false");
    if (toastTimer) clearTimeout(toastTimer);
    toastTimer = setTimeout(() => {
      toastEl.classList.remove("is-visible");
      toastEl.setAttribute("aria-hidden", "true");
    }, 1500);
  }

  // Element-Role 1: Progressive Numeric Counters
  function formatCounterTarget(el) {
    const target = parseFloat(el.dataset.countTo);
    const prefix = el.dataset.countPrefix || "";
    const suffix = el.dataset.countSuffix || "";
    const decimals = parseInt(el.dataset.countDecimals || "0", 10);
    const useComma = el.dataset.countComma === "true";
    const raw = decimals > 0 ? target.toFixed(decimals) : Math.round(target).toString();
    const formatted = useComma ? Number(raw).toLocaleString("en-US") : raw;
    el.textContent = `${prefix}${formatted}${suffix}`;
  }

  function finalizeAllCounters() {
    document.querySelectorAll("[data-count-to]").forEach(formatCounterTarget);
  }

  function animateCounters(slide) {
    if (!window.gsap) return null;
    const tl = window.gsap.timeline();
    const els = Array.from(slide.querySelectorAll("[data-count-to]"));
    if (!els.length) return tl;

    const proxy = { p: 0 };
    tl.to(
      proxy,
      {
        p: 1,
        duration: 2.2,
        ease: "power3.out",
        onUpdate: () => {
          els.forEach((el) => {
            const target = parseFloat(el.dataset.countTo);
            const prefix = el.dataset.countPrefix || "";
            const suffix = el.dataset.countSuffix || "";
            const decimals = parseInt(el.dataset.countDecimals || "0", 10);
            const useComma = el.dataset.countComma === "true";
            const val = proxy.p * target;
            const raw = decimals > 0 ? val.toFixed(decimals) : Math.round(val).toString();
            const formatted = useComma ? Number(raw).toLocaleString("en-US") : raw;
            el.textContent = `${prefix}${formatted}${suffix}`;
          });
        },
        onComplete: () => els.forEach(formatCounterTarget),
      },
      0
    );
    return tl;
  }

  function finalizePrintState() {
    if (activeTimeline) {
      activeTimeline.kill();
      activeTimeline = null;
    }
    if (ambientTween) {
      ambientTween.kill();
      ambientTween = null;
    }
    if (leavingTween) {
      leavingTween.kill();
      leavingTween = null;
    }
    killSlide6DrawerTween(false);
    clearStepTimelines(true);
    finalizeAllCounters();
    finalizeStaticVisuals();
    if (window.gsap) {
      window.gsap.set("svg *", { clearProps: "transform,opacity,strokeDasharray,strokeDashoffset" });
    }
    closeOverlays();
    toggleNotes(false);
  }

  window.addEventListener("beforeprint", finalizePrintState);

  // Helper: Geometric clip-path reveal for scientific figures & schematics
  function revealFigure(tl, el, fromInset, at) {
    if (!el || !window.gsap) return;
    tl.fromTo(
      el,
      { opacity: 0.4, clipPath: fromInset, scale: 0.985 },
      {
        opacity: 1,
        clipPath: "inset(0% 0% 0% 0%)",
        scale: 1,
        duration: 0.95,
        ease: "power3.inOut",
        onComplete: () => window.gsap.set(el, { clearProps: "clipPath,transform" }),
      },
      at
    );
  }

  // Helper: Single Stripe-style shimmer sweep across a critical highlight card
  function triggerShimmer(tl, el, at) {
    if (!el || !window.gsap) return;
    el.classList.add("shimmer-host");
    let beam = el.querySelector(".shimmer-beam");
    if (!beam) {
      beam = document.createElement("span");
      beam.className = "shimmer-beam";
      beam.setAttribute("aria-hidden", "true");
      el.appendChild(beam);
    }
    tl.fromTo(beam, { xPercent: -130, opacity: 0.9 }, { xPercent: 320, opacity: 0, duration: 1.05, ease: "power2.inOut" }, at);
  }

  // Helper: Slide 8 Live Void Swelling Curve Sweep (0 -> 200 dpa)
  function animateSlide8Swelling(slide, tl, at, instant) {
    const clipRect = slide.querySelector("#s08-plotRevealClip rect");
    const callouts = slide.querySelectorAll(".s08-callout");
    if (!window.gsap) {
      if (clipRect) clipRect.setAttribute("width", "485");
      callouts.forEach((c) => (c.style.opacity = "1"));
      return;
    }
    if (instant) {
      if (clipRect) clipRect.setAttribute("width", "485");
      window.gsap.set(callouts, { opacity: 1, clearProps: "transform" });
      return;
    }
    if (clipRect) {
      tl.fromTo(
        clipRect,
        { attr: { width: 0 } },
        { attr: { width: 485 }, duration: 2.15, ease: "power2.inOut" },
        at
      );
    }
    if (callouts.length) {
      tl.fromTo(
        callouts,
        { opacity: 0, y: 6 },
        { opacity: 1, y: 0, duration: 0.52, stagger: 0.22, ease: "power2.out", clearProps: "transform" },
        at + 0.85
      );
    }
  }

  // Helper: Slide 10 Physical Mechanism Micro-SVG Animation (flicker-free via immediateRender + autoAlpha)
  function playLeverMicroSvg(card, targetTl, baseAt) {
    if (!card || !window.gsap) return;
    const gsap = window.gsap;
    if (!targetTl && card._svgTl) {
      card._svgTl.progress(1).kill();
    }
    const tl = targetTl || (card._svgTl = gsap.timeline());
    const at = typeof baseAt === "number" ? baseAt : 0;

    const barrierSvg = card.querySelector(".lever-svg--barrier");
    if (barrierSvg) {
      const fluxL = barrierSvg.querySelector(".svg-flux-left");
      const fluxR = barrierSvg.querySelector(".svg-flux-right");
      const shield = barrierSvg.querySelector(".svg-barrier-shield");
      const blockedLbl = barrierSvg.querySelector(".svg-blocked-lbl");
      if (shield) tl.fromTo(shield, { scaleY: 0, transformOrigin: "center center" }, { scaleY: 1, duration: 0.46, ease: "power2.out", immediateRender: true }, at);
      if (fluxL) tl.fromTo(fluxL, { x: -20, autoAlpha: 0 }, { x: 0, autoAlpha: 1, duration: 0.52, ease: "power2.out", immediateRender: true }, at + 0.06);
      if (fluxR) tl.fromTo(fluxR, { x: 20, autoAlpha: 0 }, { x: 0, autoAlpha: 1, duration: 0.52, ease: "power2.out", immediateRender: true }, at + 0.06);
      if (blockedLbl) tl.fromTo(blockedLbl, { autoAlpha: 0, y: 4 }, { autoAlpha: 1, y: 0, duration: 0.4, immediateRender: true }, at + 0.32);
    }

    const dopantsSvg = card.querySelector(".lever-svg--dopants");
    if (dopantsSvg) {
      const traps = dopantsSvg.querySelectorAll(".svg-trap");
      const lnBonds = dopantsSvg.querySelectorAll(".svg-ln-bond");
      if (traps.length) {
        gsap.set(traps, { scale: 0.45, transformOrigin: "center center", autoAlpha: 0 });
        tl.to(traps, { scale: 1, autoAlpha: 1, duration: 0.46, stagger: 0.09, ease: "back.out(1.7)" }, at);
      }
      if (lnBonds.length) {
        gsap.set(lnBonds, { x: -14, autoAlpha: 0 });
        tl.to(lnBonds, { x: 0, autoAlpha: 1, duration: 0.44, stagger: 0.09, ease: "power2.out" }, at + 0.16);
      }
    }

    const annularSvg = card.querySelector(".lever-svg--annular");
    if (annularSvg) {
      const annRings = annularSvg.querySelectorAll(".svg-ann-ring");
      const annDots = annularSvg.querySelectorAll(".svg-ann-dot");
      const annLines = annularSvg.querySelectorAll(".svg-ann-line");
      const annHalos = annularSvg.querySelectorAll(".svg-ann-halo");
      const annLbls = annularSvg.querySelectorAll(".svg-ann-lbl");
      if (annRings.length) tl.fromTo(annRings, { scale: 0.45, svgOrigin: "84 46", autoAlpha: 0 }, { scale: 1, autoAlpha: 1, duration: 0.46, stagger: 0.06, ease: "power3.out", immediateRender: true }, at);
      if (annDots.length) tl.fromTo(annDots, { scale: 0, autoAlpha: 0, transformOrigin: "center center" }, { scale: 1, autoAlpha: 1, duration: 0.28, stagger: 0.06, ease: "back.out(1.8)", immediateRender: true }, at + 0.22);
      annLines.forEach((ln, idx) => {
        const len = Math.ceil(ln.getTotalLength ? ln.getTotalLength() : 70) + 2;
        gsap.set(ln, { strokeDasharray: len, strokeDashoffset: len });
        tl.to(ln, { strokeDashoffset: 0, duration: 0.36, ease: "power2.out", onComplete: () => gsap.set(ln, { clearProps: "strokeDasharray,strokeDashoffset" }) }, at + 0.26 + idx * 0.06);
      });
      annHalos.forEach((hl) => {
        const idx = parseInt(hl.getAttribute("data-halo-idx") || "0", 10);
        const len = Math.ceil(hl.getTotalLength ? hl.getTotalLength() : 70) + 2;
        gsap.set(hl, { strokeDasharray: len, strokeDashoffset: len });
        tl.to(hl, { strokeDashoffset: 0, duration: 0.36, ease: "power2.out", onComplete: () => gsap.set(hl, { clearProps: "strokeDasharray,strokeDashoffset" }) }, at + 0.26 + idx * 0.06);
      });
      if (annLbls.length) tl.fromTo(annLbls, { autoAlpha: 0, x: 6 }, { autoAlpha: 1, x: 0, duration: 0.34, stagger: 0.06, ease: "power2.out", immediateRender: true, clearProps: "transform" }, at + 0.34);
    }

    const odsSvg = card.querySelector(".lever-svg--ods");
    if (odsSvg) {
      const odsClip = odsSvg.querySelector("#s10-odsClip rect");
      const oxides = odsSvg.querySelectorAll(".svg-oxide");
      const heDots = odsSvg.querySelectorAll(".svg-he");
      if (oxides.length) tl.fromTo(oxides, { scale: 0, transformOrigin: "center center" }, { scale: 1, duration: 0.42, stagger: 0.06, ease: "back.out(2)", immediateRender: true }, at);
      if (odsClip) {
        tl.fromTo(odsClip, { attr: { width: 0 } }, { attr: { width: 380 }, duration: 0.72, ease: "power2.out", immediateRender: true }, at + 0.1);
      }
      if (heDots.length) tl.fromTo(heDots, { scale: 0, autoAlpha: 0, transformOrigin: "center center" }, { scale: 1, autoAlpha: 1, duration: 0.36, stagger: 0.07, ease: "back.out(2)", immediateRender: true }, at + 0.28);
    }
  }

  function startSlide10Ambient(slide) {
    if (!AMBIENT_FX.slide10MicroLoops || !window.gsap) return;
    if (ambientTween) {
      ambientTween.kill();
      ambientTween = null;
    }
    const gsap = window.gsap;
    const fluxL = slide.querySelector(".lever-svg--barrier .svg-flux-left");
    const fluxR = slide.querySelector(".lever-svg--barrier .svg-flux-right");
    const shield = slide.querySelector(".lever-svg--barrier .svg-barrier-shield");
    const traps = slide.querySelectorAll(".lever-svg--dopants .svg-trap");
    const oxides = slide.querySelectorAll(".lever-svg--ods .svg-oxide");
    ambientTween = gsap.timeline({ repeat: -1, repeatDelay: 5.5, delay: 1.6 });
    if (fluxL) {
      ambientTween
        .to(fluxL, { x: 5, duration: 0.28, ease: "power2.in" }, 0)
        .to(fluxL, { x: 0, duration: 0.65, ease: "elastic.out(1, 0.45)" }, 0.28);
    }
    if (fluxR) {
      ambientTween
        .to(fluxR, { x: -5, duration: 0.28, ease: "power2.in" }, 0)
        .to(fluxR, { x: 0, duration: 0.65, ease: "elastic.out(1, 0.45)" }, 0.28);
    }
    if (shield) {
      ambientTween.to(shield, { strokeWidth: 4.2, stroke: "#FDE68A", opacity: 1, duration: 0.16, yoyo: true, repeat: 1, ease: "power2.out" }, 0.24);
    }
    if (traps.length) ambientTween.to(traps, { scale: 1.08, transformOrigin: "center center", duration: 0.55, stagger: 0.12, yoyo: true, repeat: 1, ease: "sine.inOut" }, 0.2);
    if (oxides.length) ambientTween.to(oxides, { scale: 1.25, transformOrigin: "center center", duration: 0.5, stagger: 0.1, yoyo: true, repeat: 1, ease: "sine.inOut" }, 0.4);
  }

  function startSlide12Ambient(slide) {
    if (!AMBIENT_FX.slide12BridgePulse || !window.gsap) return;
    const pulses = slide.querySelectorAll(".s12-bridge-pulse");
    if (!pulses.length) return;
    if (ambientTween) {
      ambientTween.kill();
      ambientTween = null;
    }
    ambientTween = window.gsap.timeline({ repeat: -1, repeatDelay: 4.5, delay: 1.0 });
    ambientTween
      .fromTo(pulses, { y: 0, opacity: 0 }, { opacity: 1, duration: 0.22 }, 0)
      .to(pulses, { y: 66, duration: 1.35, ease: "power1.inOut" }, 0.08)
      .to(pulses, { opacity: 0, duration: 0.25 }, 1.25);
  }

  function startSlide6Ambient(slide) {
    if (!AMBIENT_FX.slide6StepWave || !window.gsap) return;
    const dots = slide.querySelectorAll(".step-item__dot");
    if (!dots.length) return;
    if (ambientTween) {
      ambientTween.kill();
      ambientTween = null;
    }
    ambientTween = window.gsap.timeline({ repeat: -1, repeatDelay: 5.5, delay: 1.5 });
    dots.forEach((d, i) => {
      ambientTween.to(d, { scale: 1.24, boxShadow: "0 0 12px rgba(224,90,0,0.65)", duration: 0.4, yoyo: true, repeat: 1, ease: "sine.inOut" }, i * 0.32);
    });
  }

  // Footer Step-Dots UI (only shown on Step-Build slides when Step-Build is ON)
  function getSlideStepNumbers(slide) {
    const nums = new Set();
    slide.querySelectorAll("[data-step]").forEach((el) => {
      const n = parseInt(el.dataset.step, 10);
      if (!Number.isNaN(n)) nums.add(n);
    });
    return Array.from(nums).sort((a, b) => a - b);
  }

  function syncFooterStepDots(slide) {
    const rightGroup = slide?.querySelector(".slide-footer__right-group");
    if (!rightGroup) return;
    let dotsWrap = rightGroup.querySelector(".footer-step-dots");
    const total = currentSlideSteps.length;
    if (!stepBuildEnabled || total === 0) {
      if (dotsWrap) dotsWrap.remove();
      return;
    }
    if (!dotsWrap) {
      dotsWrap = document.createElement("span");
      dotsWrap.className = "footer-step-dots";
      dotsWrap.setAttribute("aria-hidden", "true");
      const slideCounter = rightGroup.querySelector(".slide-footer__right");
      rightGroup.insertBefore(dotsWrap, slideCounter || null);
    }
    dotsWrap.innerHTML = "";
    for (let i = 0; i < total; i++) {
      const dot = document.createElement("span");
      dot.className = `footer-step-dot${i < currentStepIdx ? " is-revealed" : ""}`;
      dotsWrap.appendChild(dot);
    }
  }

  let s06DrawerTween = null;

  function killSlide6DrawerTween(snapToComplete) {
    if (s06DrawerTween) {
      if (snapToComplete) s06DrawerTween.progress(1);
      s06DrawerTween.kill();
      s06DrawerTween = null;
    }
  }

  function resetSlide6DrawerState(slide, compact) {
    killSlide6DrawerTween(false);
    const figCard = slide.querySelector(".figure-card");
    const legendList = slide.querySelector(".fig-legend-list");
    const rows = slide.querySelectorAll(".fig-legend-row");
    if (figCard) {
      figCard.classList.remove("is-s06-expanding");
      figCard.classList.toggle("is-s06-compact", Boolean(compact));
      if (window.gsap) window.gsap.set(figCard, { clearProps: "height,alignSelf" });
    }
    if (legendList && window.gsap) {
      window.gsap.set(legendList, { clearProps: "height,marginTop,overflow,opacity" });
    }
    if (rows.length && window.gsap) {
      window.gsap.set(rows, { clearProps: "opacity,transform,clipPath" });
    }
  }

  function initStepStateForSlide(slide, revealAll) {
    currentSlideSteps = getSlideStepNumbers(slide);
    const hasSteps = currentSlideSteps.length > 0;
    const slideId = slide.dataset.slideId || "";
    clearStepTimelines(false);
    if (!hasSteps) {
      currentStepIdx = 0;
      syncFooterStepDots(slide);
      return false;
    }
    if (stepBuildEnabled && !revealAll) {
      currentStepIdx = 0;
      slide.querySelectorAll("[data-step]").forEach((el) => el.classList.add("is-step-hidden"));
      if (slideId === "in-pile") resetSlide6DrawerState(slide, true);
      syncFooterStepDots(slide);
      return true; // waiting on steps
    } else {
      currentStepIdx = currentSlideSteps.length;
      slide.querySelectorAll("[data-step]").forEach((el) => el.classList.remove("is-step-hidden"));
      if (slideId === "in-pile") resetSlide6DrawerState(slide, false);
      syncFooterStepDots(slide);
      return false; // fully revealed
    }
  }

  // Structure-Targeted Motion Grammar + High-Impact Scientific Highlights
  function playSlideEntrance(slide, isWaitingSteps) {
    if (!window.gsap || prefersReducedMotion || isStatic) {
      finalizeStaticVisuals();
      return;
    }

    if (activeTimeline) {
      activeTimeline.kill();
      activeTimeline = null;
    }
    if (ambientTween) {
      ambientTween.kill();
      ambientTween = null;
    }
    window.gsap.killTweensOf(".cover-core-pulse");

    const gsap = window.gsap;
    const tl = gsap.timeline();
    activeTimeline = tl;
    const slideId = slide.dataset.slideId || "";

    // Slide 1 (Cover): Outer-to-Inner Hex Lattice Draw (Ring 2 -> Ring 1 -> Ring 0) + Charge Cycle
    if (slideId === "cover") {
      const outerShapes = slide.querySelectorAll(".cover-hex-grid .hex-ring-2, .cover-hex-grid .hex-ring-1");
      const centerHex = slide.querySelector(".cover-hex-grid .hex-ring-0");
      const centerCircle = slide.querySelector('.cover-hex-grid g circle[stroke="#FBBF24"]');
      const allHexCells = slide.querySelectorAll(".cover-hex-grid .hex-cell");
      const ring0 = slide.querySelector(".cover-hex-grid .hex-ring-0");
      const ring1 = slide.querySelectorAll(".cover-hex-grid .hex-ring-1");
      const ring2 = slide.querySelectorAll(".cover-hex-grid .hex-ring-2");
      const allStrokes = [...outerShapes, centerHex, centerCircle].filter(Boolean);
      if (allHexCells.length) {
        gsap.set(allHexCells, { fillOpacity: 0, clearProps: "stroke,strokeOpacity,strokeWidth" });
      }
      allStrokes.forEach((el) => {
        const len = Math.ceil(el.getTotalLength ? el.getTotalLength() : 200) + 2;
        gsap.set(el, { strokeDasharray: len, strokeDashoffset: len });
      });
      const coreNode = slide.querySelector('.cover-hex-grid circle[fill="#E05A00"]');
      const coreGlow = slide.querySelector('.cover-hex-grid circle[fill="url(#coreGlow)"]');
      const corePulse = slide.querySelector(".cover-core-pulse");
      const coverTitle = slide.querySelector(".cover-title");
      tl.to(outerShapes, {
        strokeDashoffset: 0,
        duration: 1.25,
        stagger: 0.08,
        ease: "power2.inOut",
        onComplete: () => gsap.set(outerShapes, { clearProps: "strokeDasharray,strokeDashoffset" }),
      }, 0.05);
      if (centerHex) {
        tl.to(centerHex, {
          strokeDashoffset: 0,
          duration: 0.9,
          ease: "expo.out",
          onComplete: () => gsap.set(centerHex, { clearProps: "strokeDasharray,strokeDashoffset" }),
        }, 0.72);
      }
      if (centerCircle) {
        tl.to(centerCircle, {
          strokeDashoffset: 0,
          duration: 0.8,
          ease: "power2.inOut",
          onComplete: () => gsap.set(centerCircle, { clearProps: "strokeDasharray,strokeDashoffset" }),
        }, 0.92);
      }
      tl.fromTo(slide.querySelector(".cover-badge"), { opacity: 0, y: -14 }, { opacity: 1, y: 0, duration: 0.65, ease: "power2.out", clearProps: "transform" }, 0.1)
        .fromTo(
          coverTitle,
          { opacity: 0, y: 24, clipPath: "inset(0% 0% 100% 0%)" },
          {
            opacity: 1,
            y: 0,
            clipPath: "inset(0% 0% 0% 0%)",
            duration: 0.95,
            ease: "power4.out",
            onComplete: () => gsap.set(coverTitle, { clearProps: "clipPath,transform" }),
          },
          0.18
        )
        .fromTo(slide.querySelector(".cover-accent-rule"), { scaleX: 0, transformOrigin: "left center" }, { scaleX: 1, duration: 0.85, ease: "expo.out" }, 0.42)
        .fromTo(slide.querySelector(".cover-subtitle"), { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.72, ease: "power2.out", clearProps: "transform" }, 0.52)
        .fromTo(slide.querySelectorAll(".cover-tag"), { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.55, stagger: 0.09, ease: "back.out(1.4)", clearProps: "transform" }, 0.64)
        .fromTo(slide.querySelector(".cover-footer"), { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.65, clearProps: "transform" }, 0.78);
      if (coreNode) {
        tl.fromTo(coreNode, { scale: 0.3, transformOrigin: "center center", opacity: 0 }, { scale: 1, opacity: 1, duration: 0.8, ease: "back.out(2.2)" }, 1.05);
      }
      if (AMBIENT_FX.slide1HexChargeCycle && allHexCells.length) {
        ambientTween = gsap.timeline({ repeat: -1, yoyo: true, repeatDelay: 0.25, delay: 1.2 });
        if (coreGlow) {
          ambientTween.fromTo(
            coreGlow,
            { opacity: 0.38, scale: 0.92, svgOrigin: "200 196" },
            { opacity: 0.95, scale: 1.14, duration: 2.8, ease: "sine.inOut" },
            0
          );
        }
        if (coreNode) {
          ambientTween.fromTo(
            coreNode,
            { scale: 0.95, svgOrigin: "200 172" },
            { scale: 1.18, fill: "#FDE68A", duration: 2.8, ease: "sine.inOut" },
            0
          );
        }
        if (centerCircle) {
          ambientTween.to(centerCircle, { stroke: "#FEF3C7", strokeWidth: 2.8, duration: 2.8, ease: "sine.inOut" }, 0);
        }
        if (ring0) {
          ambientTween.to(ring0, { fillOpacity: 0.48, stroke: "#FDE68A", strokeWidth: 3.2, duration: 1.4, ease: "sine.inOut" }, 0);
        }
        if (ring1.length) {
          ambientTween.to(ring1, { fillOpacity: 0.30, stroke: "#FBBF24", strokeOpacity: 0.9, strokeWidth: 2.0, duration: 1.6, stagger: 0.12, ease: "sine.inOut" }, 0.35);
        }
        if (ring2.length) {
          ambientTween.to(ring2, { fillOpacity: 0.16, stroke: "#F59E0B", strokeOpacity: 0.72, strokeWidth: 1.6, duration: 1.6, stagger: 0.12, ease: "sine.inOut" }, 0.95);
        }
        if (corePulse) {
          gsap.killTweensOf(corePulse);
          gsap.fromTo(
            corePulse,
            { attr: { r: 16 }, opacity: 0.85, strokeWidth: 2.4 },
            { attr: { r: 162 }, opacity: 0, strokeWidth: 0.6, duration: 3.2, repeat: -1, ease: "power1.out", delay: 1.2 }
          );
        }
      } else if (AMBIENT_FX.slide1CorePulse) {
        ambientTween = gsap.timeline({ repeat: -1, repeatDelay: 4.5, delay: 2.2 });
        if (coreGlow) {
          ambientTween.fromTo(coreGlow, { opacity: 0.55, scale: 0.9, transformOrigin: "center center" }, { opacity: 1, scale: 1.14, duration: 1.8, yoyo: true, repeat: 1, ease: "sine.inOut" }, 0);
        }
        if (corePulse) {
          ambientTween.fromTo(corePulse, { scale: 1, opacity: 0.82, transformOrigin: "center center" }, { scale: 3.1, opacity: 0, duration: 3.4, ease: "power2.out" }, 0);
        }
        if (coreNode) {
          ambientTween.fromTo(coreNode, { scale: 1, transformOrigin: "center center" }, { scale: 1.18, duration: 1.6, yoyo: true, repeat: 1, ease: "sine.inOut" }, 0);
        }
      }
      return;
    }

    // Shared Instrument/CAD Precision Reveal for Header Section Tag, Hairline Trace & Takeaway (~0.85-0.95s)
    const sectionTag = slide.querySelector(".slide-header__section");
    const headerTrace = slide.querySelector(".slide-header__trace");
    const takeaway = slide.querySelector(".slide-header__takeaway");
    if (sectionTag) {
      tl.fromTo(
        sectionTag,
        { opacity: 0, y: 14, clipPath: "inset(0% 0% 100% 0%)" },
        {
          opacity: 1,
          y: 0,
          clipPath: "inset(0% 0% 0% 0%)",
          duration: 0.85,
          ease: "power2.out",
          onComplete: () => gsap.set(sectionTag, { clearProps: "clipPath,transform" }),
        },
        0.10
      );
    }
    if (headerTrace) {
      tl.fromTo(
        headerTrace,
        { scaleX: 0, opacity: 0.95 },
        { scaleX: 1, opacity: 0.95, duration: 1.05, ease: "power2.out" },
        0.12
      ).to(
        headerTrace,
        { opacity: 0.25, duration: 0.60, ease: "power2.out" },
        1.05
      );
    }
    if (takeaway) {
      tl.fromTo(
        takeaway,
        { opacity: 0, y: 20, clipPath: "inset(0% 0% 100% 0%)" },
        {
          opacity: 1,
          y: 0,
          clipPath: "inset(0% 0% 0% 0%)",
          duration: 0.95,
          ease: "power2.out",
          onComplete: () => gsap.set(takeaway, { clearProps: "clipPath,transform" }),
        },
        0.14
      );
    }

    // Slide 2: 3-Col Mandate Drop + Parabolic Counters + Opposing Geometric Wipe Visuals
    if (slideId === "mandate") {
      const tiles = slide.querySelectorAll(".mandate-tile");
      const auroraFig = slide.querySelector(".aurora-col > .figure-card");
      const mapFig = slide.querySelector(".dual-visual > .figure-card");
      const mini = slide.querySelector(".aurora-mini-card");
      tl.fromTo(tiles, { opacity: 0, y: -20 }, { opacity: 1, y: 0, duration: 0.82, stagger: 0.13, ease: "power2.out", clearProps: "transform" }, 0.22);
      const c = animateCounters(slide);
      if (c) tl.add(c, 0.42);
      if (auroraFig) revealFigure(tl, auroraFig, "inset(0% 100% 0% 0%)", 0.38);
      if (mapFig) revealFigure(tl, mapFig, "inset(0% 0% 0% 100%)", 0.38);
      if (mini) tl.fromTo(mini, { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.78, ease: "power2.out", clearProps: "transform" }, 0.60);
      return;
    }

    // Slide 3: Inline Fuel Pin Assembly + Concentric Rings + Spec Sheet Rows Cascade
    if (slideId === "pin-arch") {
      const fig = slide.querySelector(".figure-card");
      const clad = slide.querySelectorAll(".s03-clad");
      const na = slide.querySelectorAll(".s03-na");
      const slug = slide.querySelectorAll(".s03-slug");
      const plenum = slide.querySelectorAll(".s03-plenum");
      const wire = slide.querySelectorAll(".s03-wire");
      const leaders = slide.querySelectorAll(".s03-leader");
      const callouts = slide.querySelectorAll(".s03-callout text, .s03-callout rect, .s03-callout circle");
      const rows = slide.querySelectorAll(".spec-sheet tbody tr");
      const bullets = slide.querySelectorAll(".bullet-list li");

      if (fig) revealFigure(tl, fig, "inset(0% 100% 0% 0%)", 0.22);
      if (clad.length) tl.fromTo(clad, { opacity: 0, scale: 0.94, transformOrigin: "center center" }, { opacity: 1, scale: 1, duration: 0.65, ease: "power2.out", clearProps: "transform" }, 0.34);
      if (na.length) tl.fromTo(na, { opacity: 0, scale: 0.9, transformOrigin: "center center" }, { opacity: 1, scale: 1, duration: 0.60, ease: "power2.out", clearProps: "transform" }, 0.44);
      if (slug.length) tl.fromTo(slug, { opacity: 0, scale: 0.84, transformOrigin: "center center" }, { opacity: 1, scale: 1, duration: 0.65, ease: "back.out(1.4)", clearProps: "transform" }, 0.54);
      if (plenum.length) tl.fromTo(plenum, { opacity: 0, scaleX: 0.6, transformOrigin: "left center" }, { opacity: 1, scaleX: 1, duration: 0.65, ease: "power2.out", clearProps: "transform" }, 0.64);
      if (wire.length) tl.fromTo(wire, { opacity: 0 }, { opacity: 1, duration: 0.5 }, 0.72);
      if (leaders.length) {
        leaders.forEach((ln) => {
          const len = ln.getTotalLength ? ln.getTotalLength() : 90;
          gsap.set(ln, { strokeDasharray: len, strokeDashoffset: len });
        });
        tl.to(leaders, { strokeDashoffset: 0, duration: 0.62, stagger: 0.06, ease: "power2.out" }, 0.74);
      }
      if (callouts.length) tl.fromTo(callouts, { opacity: 0 }, { opacity: 1, duration: 0.45, stagger: 0.025 }, 0.80);
      if (rows.length) tl.fromTo(rows, { opacity: 0, x: 24 }, { opacity: 1, x: 0, duration: 0.76, stagger: 0.11, ease: "power2.out", clearProps: "transform" }, 0.28);
      if (bullets.length) tl.fromTo(bullets, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.78, stagger: 0.13, ease: "power2.out", clearProps: "transform" }, 0.62);
      return;
    }

    // Slide 4: 3D Phase Domino + Isotropic Glow + Left-to-Right Bars + Mini-Card + Diagram
    if (slideId === "metallurgy") {
      const nodes = slide.querySelectorAll(".phase-node");
      const isoNode = slide.querySelector(".phase-node--iso");
      const arrows = slide.querySelectorAll(".phase-arrow");
      const bars = slide.querySelectorAll(".bar-fill");
      const mini = slide.querySelector(".prop-mini-card");
      const bullets = slide.querySelectorAll(".bullet-list li");
      const fig = slide.querySelector(".figure-card");
      if (isoNode) isoNode.classList.remove("is-lit");
      tl.fromTo(nodes, { opacity: 0, y: -10 }, { opacity: 1, y: 0, duration: 0.76, stagger: 0.11, ease: "power2.out", clearProps: "transform" }, 0.22)
        .fromTo(arrows, { opacity: 0, x: -6 }, { opacity: 1, x: 0, duration: 0.46, stagger: 0.11, ease: "power2.out", clearProps: "transform" }, 0.26);
      bars.forEach((b, i) => {
        if (!b.dataset.targetWidth) {
          b.dataset.targetWidth = b.getAttribute("width") || "0";
        }
        const targetW = parseFloat(b.dataset.targetWidth);
        tl.fromTo(
          b,
          { attr: { width: 0 } },
          { attr: { width: targetW }, duration: 1.4, ease: "expo.out" },
          0.42 + i * 0.18
        );
      });
      if (isoNode) tl.call(() => isoNode.classList.add("is-lit"), null, 0.88);
      if (mini) tl.fromTo(mini, { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.72, ease: "power2.out", clearProps: "transform" }, 0.56);
      if (bullets.length) tl.fromTo(bullets, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.76, stagger: 0.13, ease: "power2.out", clearProps: "transform" }, 0.64);
      if (fig) revealFigure(tl, fig, "inset(0% 0% 0% 100%)", 0.34);
      if (AMBIENT_FX.slide4PhaseWave && nodes.length) {
        ambientTween = gsap.timeline({ repeat: -1, repeatDelay: 5.5, delay: 2.0 });
        nodes.forEach((n, i) => {
          const rect = n.querySelector("rect");
          if (!rect) return;
          const isIso = n.classList.contains("phase-node--iso");
          ambientTween.to(rect, { stroke: isIso ? "#15803D" : "#E05A00", strokeWidth: 2, duration: 0.35, yoyo: true, repeat: 1, ease: "sine.inOut" }, i * 0.24);
        });
      }
      return;
    }

    // Slide 5: Uniform CSS Grid Fabrication Flow (Stage 01 -> 02 -> 03) + Right Weld Panel
    if (slideId === "fabrication") {
      const figs = slide.querySelectorAll(".dual-panel-row .figure-card");
      const stages = slide.querySelectorAll(".s05-stage");
      const connWraps = slide.querySelectorAll(".s05-conn-wrap");
      const miniBoxes = slide.querySelectorAll(".fig-mini-box");

      if (figs[0]) revealFigure(tl, figs[0], "inset(0% 100% 0% 0%)", 0.22);
      stages.forEach((st, idx) => {
        const baseAt = 0.30 + idx * 0.36;
        const steps = st.querySelectorAll(".s05-step");
        tl.fromTo(st, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.52, ease: "power2.out", clearProps: "transform" }, baseAt);
        if (steps.length) {
          tl.fromTo(steps, { opacity: 0, x: -10 }, { opacity: 1, x: 0, duration: 0.46, stagger: 0.08, ease: "power2.out", clearProps: "transform" }, baseAt + 0.06);
        }
        if (connWraps[idx]) {
          tl.fromTo(connWraps[idx], { opacity: 0, y: -4 }, { opacity: 1, y: 0, duration: 0.32, ease: "power2.out", clearProps: "transform" }, baseAt + 0.28);
        }
      });

      if (figs[1]) revealFigure(tl, figs[1], "inset(100% 0% 0% 0%)", 0.34);
      if (miniBoxes.length) {
        tl.fromTo(miniBoxes, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.70, stagger: 0.15, ease: "power2.out", clearProps: "transform" }, 0.62);
      }
      return;
    }

    // Slide 6: Entrance (01 + Compact SEM-EDS Image) -> Step 1 (Legend Drawer Unfold A-B, C-D, E-F) -> Steps 2-4 (02, 03, 04)
    if (slideId === "in-pile") {
      const fig = slide.querySelector(".figure-card");
      const legendRows = slide.querySelectorAll(".fig-legend-row");
      const firstItem = slide.querySelector(".step-item:not([data-step])");
      const firstDot = firstItem ? firstItem.querySelector(".step-item__dot") : null;
      const items = slide.querySelectorAll(".step-item");
      const dots = slide.querySelectorAll(".step-item__dot");

      if (fig) revealFigure(tl, fig, "inset(0% 0% 0% 100%)", 0.26);
      if (isWaitingSteps) {
        if (firstItem) tl.fromTo(firstItem, { opacity: 0, x: -24 }, { opacity: 1, x: 0, duration: 0.78, ease: "power2.out", clearProps: "transform" }, 0.22);
        if (firstDot) tl.fromTo(firstDot, { scale: 0 }, { scale: 1, duration: 0.56, ease: "back.out(2)", clearProps: "transform" }, 0.28);
      } else {
        resetSlide6DrawerState(slide, false);
        if (items.length) tl.fromTo(items, { opacity: 0, x: -24 }, { opacity: 1, x: 0, duration: 0.78, stagger: 0.15, ease: "power2.out", clearProps: "transform" }, 0.22);
        if (dots.length) tl.fromTo(dots, { scale: 0 }, { scale: 1, duration: 0.58, stagger: 0.15, ease: "back.out(2)", clearProps: "transform" }, 0.28);
        if (legendRows.length) {
          tl.fromTo(legendRows, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.66, stagger: 0.12, ease: "power2.out", clearProps: "transform" }, 0.48);
        }
        startSlide6Ambient(slide);
      }
      return;
    }

    // Slide 7: Causal Chain 01->02->03 (with Step-Build support) + Single Brief Pulse on 03 + Metallography 2x2
    if (slideId === "fcci") {
      const firstCard = slide.querySelector(".chain-card:not([data-step])");
      const allCards = slide.querySelectorAll(".chain-card");
      const critical = slide.querySelector(".chain-card--critical");
      const fig = slide.querySelector(".figure-card");
      const miniBoxes = slide.querySelectorAll(".fig-mini-box");
      if (critical) critical.classList.remove("is-pulsing");

      if (fig) revealFigure(tl, fig, "inset(0% 0% 0% 100%)", 0.26);
      if (miniBoxes.length) {
        tl.fromTo(miniBoxes, { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.66, stagger: 0.09, ease: "power2.out", clearProps: "transform" }, 0.48);
      }
      if (isWaitingSteps) {
        if (firstCard) tl.fromTo(firstCard, { opacity: 0, x: -24 }, { opacity: 1, x: 0, duration: 0.78, ease: "power2.out", clearProps: "transform" }, 0.22);
      } else {
        if (allCards.length) tl.fromTo(allCards, { opacity: 0, x: -24 }, { opacity: 1, x: 0, duration: 0.78, stagger: 0.15, ease: "power2.out", clearProps: "transform" }, 0.22);
        if (critical && AMBIENT_FX.slide7Thermal) {
          tl.call(() => {
            critical.classList.remove("is-pulsing");
            void critical.offsetWidth;
            critical.classList.add("is-pulsing");
          }, null, 0.78);
        }
      }
      return;
    }

    // Slide 8: Synchronized 2x6 H2H Grid + Paired 4-Step Build (01 -> Step 1: 02+Void Swelling Top -> Step 2: 03+Charpy DBTT Bottom -> Step 3: 04 -> Step 4: Verdicts)
    if (slideId === "cladding") {
      const heads = slide.querySelectorAll(".h2h-head");
      const visibleCards = isWaitingSteps
        ? slide.querySelectorAll(".h2h-card:not([data-step])")
        : slide.querySelectorAll(".h2h-card");
      const caps = slide.querySelectorAll(".h2h-grid .compare-cap-card");
      const ht9 = slide.querySelector(".compare-cap-card--ht9");
      const dbttCard = slide.querySelector(".s08-dbtt-card");
      const plots = slide.querySelectorAll(".stacked-figs-2 .figure-card");
      const clipRect = slide.querySelector("#s08-plotRevealClip rect");
      const callouts = slide.querySelectorAll(".s08-callout");
      if (ht9) ht9.classList.remove("is-pulsing");
      if (dbttCard) dbttCard.classList.remove("is-dbtt-pulsing");

      if (heads.length) tl.fromTo(heads, { opacity: 0, y: -10 }, { opacity: 1, y: 0, duration: 0.72, stagger: 0.09, ease: "power2.out", clearProps: "transform" }, 0.22);
      if (visibleCards.length) tl.fromTo(visibleCards, { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.70, stagger: 0.06, ease: "power2.out", clearProps: "transform" }, 0.28);

      if (isWaitingSteps) {
        if (clipRect) gsap.set(clipRect, { attr: { width: 0 } });
        if (callouts.length) gsap.set(callouts, { opacity: 0 });
      } else {
        if (plots[0]) revealFigure(tl, plots[0], "inset(0% 0% 0% 100%)", 0.32);
        if (plots[1]) revealFigure(tl, plots[1], "inset(0% 0% 0% 100%)", 0.44);
        if (caps.length) tl.fromTo(caps, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.70, stagger: 0.11, ease: "power2.out", clearProps: "transform" }, 0.62);
        animateSlide8Swelling(slide, tl, 0.60, false);
        if (ht9) {
          triggerShimmer(tl, ht9, 0.86);
          if (AMBIENT_FX.slide8Emerald) tl.call(() => ht9.classList.add("is-pulsing"), null, 0.98);
        }
      }
      return;
    }

    // Optional Legacy DB Slide: 4-KPI Hero Drop + Parabolic Expo Counters + Converging Bottom Split
    if (slideId === "legacy-db") {
      const kpis = slide.querySelectorAll(".kpi-card");
      const fig = slide.querySelector(".figure-card");
      const bullets = slide.querySelectorAll(".bullet-list li");
      const note = slide.querySelector(".s09-strain-note");
      if (kpis.length) {
        tl.fromTo(kpis, { opacity: 0, y: -20 }, { opacity: 1, y: 0, duration: 0.78, stagger: 0.09, ease: "power2.out", clearProps: "transform" }, 0.22);
        const c = animateCounters(slide);
        if (c) tl.add(c, 0.40);
      }
      if (fig) revealFigure(tl, fig, "inset(0% 100% 0% 0%)", 0.38);
      if (note) tl.fromTo(note, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.65, ease: "power2.out", clearProps: "transform" }, 0.64);
      if (bullets.length) tl.fromTo(bullets, { opacity: 0, x: 24 }, { opacity: 1, x: 0, duration: 0.78, stagger: 0.14, ease: "power2.out", clearProps: "transform" }, 0.46);
      return;
    }

    // Mitigation Levers: 4-Corner Diagonal Convergence + Physical Mechanism SVGs (flicker-free Step-Build)
    if (slideId === "mitigation") {
      if (isWaitingSteps) {
        const firstCard = slide.querySelector(".bento-card:not([data-step])");
        if (firstCard) {
          firstCard.classList.add("is-gsap-entering");
          tl.fromTo(
            firstCard,
            { autoAlpha: 0, x: -26, y: -18 },
            {
              autoAlpha: 1,
              x: 0,
              y: 0,
              duration: 0.80,
              ease: "power2.out",
              onComplete: () => {
                firstCard.classList.remove("is-gsap-entering");
                gsap.set(firstCard, { clearProps: "transform,opacity,visibility" });
              },
            },
            0.22
          );
          playLeverMicroSvg(firstCard, tl, 0.52);
        }
      } else {
        const cards = slide.querySelectorAll(".bento-card");
        const offsets = [
          { x: -26, y: -18 },
          { x: 26, y: -18 },
          { x: -26, y: 18 },
          { x: 26, y: 18 },
        ];
        cards.forEach((card, i) => {
          const off = offsets[i] || { x: 0, y: 18 };
          const at = 0.22 + i * 0.11;
          card.classList.add("is-gsap-entering");
          tl.fromTo(
            card,
            { autoAlpha: 0, x: off.x, y: off.y },
            {
              autoAlpha: 1,
              x: 0,
              y: 0,
              duration: 0.80,
              ease: "power2.out",
              onComplete: () => {
                card.classList.remove("is-gsap-entering");
                gsap.set(card, { clearProps: "transform,opacity,visibility" });
              },
            },
            at
          );
          playLeverMicroSvg(card, tl, at + 0.38);
        });
        startSlide10Ambient(slide);
      }
      return;
    }

    // Trade-Off Table Header + Row Cascade
    if (slideId === "tradeoff") {
      const thead = slide.querySelector(".tradeoff-table thead");
      const rows = slide.querySelectorAll(".tradeoff-table tbody tr");
      const foot = slide.querySelector(".table-footnote");
      if (thead) {
        tl.fromTo(thead, { opacity: 0, y: -10, clipPath: "inset(0% 100% 0% 0%)" }, { opacity: 1, y: 0, clipPath: "inset(0% 0% 0% 0%)", duration: 0.72, ease: "power2.out", clearProps: "clipPath,opacity,transform" }, 0.22);
      }
      if (rows.length) {
        tl.fromTo(rows, { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.72, stagger: 0.09, ease: "power2.out", clearProps: "opacity,transform" }, 0.32);
      }
      if (foot) tl.fromTo(foot, { opacity: 0 }, { opacity: 1, duration: 0.58, clearProps: "opacity" }, 0.76);
      return;
    }

    // Two-Stage Roadmap: Stage 1 -> R&D Bridge (Dual Rails) -> Stage 2 + 3 Decision Cards
    if (slideId === "roadmap") {
      const fig = slide.querySelector(".figure-card");
      const st1 = slide.querySelector(".s12-stage1");
      const bridgeLines = slide.querySelectorAll(".s12-bridge-line");
      const bridgePill = slide.querySelector(".s12-bridge-pill");
      const st2 = slide.querySelector(".s12-stage2");
      const box1 = slide.querySelector('.decision-box[data-stage="1"]');
      const boxes = slide.querySelectorAll(".decision-box");
      const stage2Card = slide.querySelector(".decision-box--green");

      if (fig) revealFigure(tl, fig, "inset(0% 100% 0% 0%)", 0.22);
      if (st1) tl.fromTo(st1, { opacity: 0, y: -14 }, { opacity: 1, y: 0, duration: 0.78, ease: "power2.out", clearProps: "transform" }, 0.32);

      if (isWaitingSteps) {
        if (box1) tl.fromTo(box1, { opacity: 0, x: 26 }, { opacity: 1, x: 0, duration: 0.78, ease: "power2.out", clearProps: "transform" }, 0.32);
      } else {
        if (bridgeLines.length) {
          bridgeLines.forEach((ln) => {
            const len = ln.getTotalLength ? ln.getTotalLength() : 75;
            gsap.set(ln, { strokeDasharray: len, strokeDashoffset: len });
          });
          tl.to(bridgeLines, { strokeDashoffset: 0, duration: 0.62, stagger: 0.09, ease: "power2.out", onComplete: () => gsap.set(bridgeLines, { clearProps: "strokeDasharray,strokeDashoffset" }) }, 0.60);
        }
        if (bridgePill) tl.fromTo(bridgePill, { scale: 0.85, opacity: 0, transformOrigin: "center center" }, { scale: 1, opacity: 1, duration: 0.56, ease: "back.out(1.6)", clearProps: "transform" }, 0.72);
        if (st2) tl.fromTo(st2, { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.78, ease: "power2.out", clearProps: "transform" }, 0.84);
        if (boxes.length) tl.fromTo(boxes, { opacity: 0, x: 28 }, { opacity: 1, x: 0, duration: 0.78, stagger: 0.16, ease: "power2.out", clearProps: "transform" }, 0.32);
        if (stage2Card) triggerShimmer(tl, stage2Card, 1.02);
        startSlide12Ambient(slide);
      }
      return;
    }

    // Technical Glossary & Acronyms: 3-Column Cascade
    if (slideId === "glossary") {
      const cols = slide.querySelectorAll(".glossary-col");
      const rows = slide.querySelectorAll(".glossary-row");
      if (cols.length) {
        tl.fromTo(cols, { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: 0.72, stagger: 0.11, ease: "power2.out", clearProps: "transform" }, 0.22);
      }
      if (rows.length) {
        tl.fromTo(rows, { opacity: 0, x: -8 }, { opacity: 1, x: 0, duration: 0.42, stagger: 0.014, ease: "power2.out", clearProps: "transform" }, 0.36);
      }
      return;
    }

    // Primary References: Categorized Two-Card Verified References Cascade
    if (slideId === "references") {
      const cards = slide.querySelectorAll(".ref-card");
      if (cards.length) tl.fromTo(cards, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.78, ease: "power2.out", clearProps: "transform" }, 0.22);
      cards.forEach((card) => {
        const items = card.querySelectorAll(".ref-item");
        if (items.length) {
          tl.fromTo(items, { opacity: 0, x: -24, y: 6 }, { opacity: 1, x: 0, y: 0, duration: 0.72, stagger: 0.10, ease: "power2.out", clearProps: "transform" }, 0.44);
        }
      });
      return;
    }

    // Closing Slide: Core-Lattice Assembly + Solemn Typographic Reveal + Ambient Containment Orbit
    if (slideId === "closing") {
      const title = slide.querySelector(".thankyou-title");
      const sub = slide.querySelector(".thankyou-sub");
      const contact = slide.querySelector(".thankyou-contact");
      const disclosure = slide.querySelector(".ai-disclosure");
      const ruleLine = slide.querySelector(".thankyou-rule line");
      const closingHex = slide.querySelector(".closing-hex-watermark");
      const closingGlow = slide.querySelector(".closing-glow-circle");
      if (closingHex) {
        const rings = closingHex.querySelectorAll(":scope > circle:not(.closing-glow-circle)");
        const hexes = closingHex.querySelectorAll("polygon");
        const coreDots = closingHex.querySelectorAll("g > circle");
        tl.fromTo(closingHex, { opacity: 0 }, { opacity: 0.48, duration: 0.7, ease: "power2.out" }, 0.04);
        if (rings.length) {
          tl.fromTo(rings, { opacity: 0, scale: 0.84, svgOrigin: "180 180" }, { opacity: 1, scale: 1, duration: 1.25, stagger: 0.14, ease: "power3.out" }, 0.08);
        }
        if (hexes.length) {
          tl.fromTo(hexes, { opacity: 0, scale: 0.72, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.72, stagger: { each: 0.055, from: "end" }, ease: "power3.out" }, 0.14);
        }
        if (coreDots.length) {
          tl.fromTo(coreDots, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.7, stagger: 0.1, ease: "back.out(1.6)" }, 0.16);
        }
      }
      if (title) tl.fromTo(title, { opacity: 0, scale: 0.88, y: 32 }, { opacity: 1, scale: 1, y: 0, duration: 1.05, ease: "power3.out", clearProps: "transform" }, 0.28);
      if (ruleLine) {
        const len = ruleLine.getTotalLength ? ruleLine.getTotalLength() : 220;
        gsap.set(ruleLine, { strokeDasharray: len, strokeDashoffset: len });
        tl.to(ruleLine, { strokeDashoffset: 0, duration: 1.05, ease: "expo.out" }, 0.54);
      }
      if (sub) tl.fromTo(sub, { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.72, ease: "power3.out", clearProps: "transform" }, 0.74);
      if (contact) tl.fromTo(contact, { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.65, ease: "power2.out", clearProps: "transform" }, 0.94);
      if (disclosure) tl.fromTo(disclosure, { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: 0.75, ease: "power2.out", clearProps: "transform" }, 1.12);
      if (AMBIENT_FX.slide15ClosingHalo && closingHex) {
        ambientTween = gsap.timeline();
        if (closingGlow) {
          ambientTween.fromTo(closingGlow, { opacity: 0.45, scale: 0.92, svgOrigin: "180 180" }, { opacity: 1, scale: 1.12, duration: 3.4, repeat: -1, yoyo: true, ease: "sine.inOut" }, 1.6);
        }
        const outerDashedRing = closingHex.querySelector("circle[stroke-dasharray]");
        if (outerDashedRing) {
          ambientTween.to(outerDashedRing, { rotation: 360, duration: 68, repeat: -1, ease: "none", svgOrigin: "180 180" }, 1.4);
        }
      }
      return;
    }
  }

  // Reveal one Step-Build beat cleanly with GSAP + slide-specific physics/climax hooks
  function revealStepBeat(slide, stepNum) {
    const slideId = slide.dataset.slideId || "";
    const targets = Array.from(slide.querySelectorAll(`[data-step="${stepNum}"]`));
    if (!targets.length) return;

    targets.forEach((el) => el.classList.remove("is-step-hidden"));
    if (!window.gsap || prefersReducedMotion || isStatic) {
      if (slideId === "in-pile" && targets.some((el) => el.classList.contains("fig-legend-list"))) {
        resetSlide6DrawerState(slide, false);
      }
      if (slideId === "cladding" && stepNum === 1) {
        animateSlide8Swelling(slide, null, 0, true);
      }
      return;
    }

    const gsap = window.gsap;
    const tl = gsap.timeline();
    activeStepTimelines.push(tl);

    if (slideId === "in-pile") {
      const legendList = targets.find((el) => el.classList.contains("fig-legend-list"));
      if (legendList) {
        killSlide6DrawerTween(true);
        const figCard = slide.querySelector(".figure-card");
        const rows = Array.from(legendList.querySelectorAll(".fig-legend-row"));
        if (figCard) {
          // Measure compact card height (image + caption only) before expanding
          figCard.classList.add("is-s06-compact");
          const startCardH = figCard.offsetHeight;

          // Measure final full-height expanded card + legend drawer height
          figCard.classList.remove("is-s06-compact");
          gsap.set(figCard, { clearProps: "height,alignSelf" });
          gsap.set(legendList, { clearProps: "height,marginTop,overflow,opacity" });
          const endCardH = figCard.offsetHeight;
          const endLegendH = legendList.offsetHeight;

          // Lock starting compact geometry and animate smooth downward expansion + caption glide
          figCard.classList.add("is-s06-expanding");
          gsap.set(figCard, { alignSelf: "start", height: startCardH });
          gsap.set(legendList, { height: 0, marginTop: 0, overflow: "hidden", opacity: 1 });
          gsap.set(rows, { opacity: 0, x: -10, clipPath: "inset(0% 100% 0% 0%)" });

          const drawerTl = gsap.timeline({
            onComplete: () => {
              figCard.classList.remove("is-s06-expanding");
              gsap.set(figCard, { clearProps: "height,alignSelf" });
              gsap.set(legendList, { clearProps: "height,marginTop,overflow,opacity" });
              gsap.set(rows, { clearProps: "opacity,transform,clipPath" });
              if (s06DrawerTween === drawerTl) s06DrawerTween = null;
            },
          });
          s06DrawerTween = drawerTl;
          drawerTl
            .to(figCard, { height: endCardH, duration: 0.72, ease: "power3.inOut" }, 0)
            .to(legendList, { height: endLegendH, marginTop: 12, duration: 0.72, ease: "power3.inOut" }, 0)
            .to(
              rows,
              {
                opacity: 1,
                x: 0,
                clipPath: "inset(0% 0% 0% 0%)",
                duration: 0.50,
                stagger: 0.14,
                ease: "power3.out",
              },
              0.14
            );
          tl.add(drawerTl, 0);
        }
      } else {
        targets.forEach((item) => {
          const dot = item.querySelector(".step-item__dot");
          tl.fromTo(item, { opacity: 0, x: -24 }, { opacity: 1, x: 0, duration: 0.44, ease: "power3.out", clearProps: "transform" }, 0);
          if (dot) tl.fromTo(dot, { scale: 0 }, { scale: 1, duration: 0.42, ease: "back.out(2)", clearProps: "transform" }, 0.08);
        });
      }
      if (currentStepIdx >= currentSlideSteps.length) {
        startSlide6Ambient(slide);
      }
      return;
    }

    if (slideId === "fcci") {
      tl.fromTo(targets, { opacity: 0, x: -24 }, { opacity: 1, x: 0, duration: 0.5, ease: "power3.out", clearProps: "transform" }, 0);
      const critical = targets.find((el) => el.classList.contains("chain-card--critical"));
      if (critical && AMBIENT_FX.slide7Thermal) {
        tl.call(() => {
          critical.classList.remove("is-pulsing");
          void critical.offsetWidth;
          critical.classList.add("is-pulsing");
        }, null, 0.24);
      }
      return;
    }

    if (slideId === "cladding") {
      const h2hTargets = targets.filter((el) => !el.classList.contains("figure-card"));
      const figTargets = targets.filter((el) => el.classList.contains("figure-card"));
      if (h2hTargets.length) {
        tl.fromTo(h2hTargets, { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.48, stagger: 0.08, ease: "power2.out", clearProps: "transform" }, 0);
      }
      if (figTargets.length) {
        gsap.killTweensOf(figTargets);
        tl.fromTo(
          figTargets,
          { opacity: 0, x: 14, y: 0, scale: 0.985 },
          { opacity: 1, x: 0, y: 0, scale: 1, duration: 0.50, ease: "power2.out", clearProps: "transform" },
          0.04
        );
      }
      if (stepNum === 1) {
        animateSlide8Swelling(slide, tl, 0.22, false);
      } else if (stepNum === 2) {
        const dbttCard = slide.querySelector(".s08-dbtt-card");
        if (dbttCard) {
          tl.call(() => {
            dbttCard.classList.remove("is-dbtt-pulsing");
            void dbttCard.offsetWidth;
            dbttCard.classList.add("is-dbtt-pulsing");
          }, null, 0.24);
        }
      } else if (stepNum === 4) {
        const ht9 = slide.querySelector(".compare-cap-card--ht9");
        if (ht9) {
          triggerShimmer(tl, ht9, 0.28);
          if (AMBIENT_FX.slide8Emerald) tl.call(() => ht9.classList.add("is-pulsing"), null, 0.45);
        }
      }
      return;
    }

    if (slideId === "mitigation") {
      targets.forEach((card) => {
        card.classList.add("is-gsap-entering");
        playLeverMicroSvg(card, tl, 0.2);
        tl.fromTo(
          card,
          { autoAlpha: 0, y: 18, scale: 0.97 },
          {
            autoAlpha: 1,
            y: 0,
            scale: 1,
            duration: 0.48,
            ease: "power3.out",
            onComplete: () => {
              card.classList.remove("is-gsap-entering");
              gsap.set(card, { clearProps: "transform,opacity,visibility" });
            },
          },
          0
        );
      });
      if (currentStepIdx >= currentSlideSteps.length) {
        startSlide10Ambient(slide);
      }
      return;
    }

    if (slideId === "roadmap") {
      if (stepNum === 1) {
        const bridge = slide.querySelector(".s12-bridge");
        const bridgeLines = slide.querySelectorAll(".s12-bridge-line");
        const bridgePill = slide.querySelector(".s12-bridge-pill");
        const st2 = slide.querySelector(".s12-stage2");
        const prop2 = slide.querySelector('.decision-box[data-stage="2"]');
        if (bridge) {
          gsap.set(bridge, { opacity: 1 });
          if (bridgeLines.length) {
            bridgeLines.forEach((ln) => {
              const len = ln.getTotalLength ? ln.getTotalLength() : 75;
              gsap.set(ln, { strokeDasharray: len, strokeDashoffset: len });
            });
            tl.to(bridgeLines, { strokeDashoffset: 0, duration: 0.46, stagger: 0.07, ease: "power2.out", onComplete: () => gsap.set(bridgeLines, { clearProps: "strokeDasharray,strokeDashoffset" }) }, 0);
          }
          if (bridgePill) tl.fromTo(bridgePill, { scale: 0.85, opacity: 0, transformOrigin: "center center" }, { scale: 1, opacity: 1, duration: 0.42, ease: "back.out(1.6)", clearProps: "transform" }, 0.14);
        }
        if (st2) tl.fromTo(st2, { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.5, ease: "power3.out", clearProps: "transform" }, 0.24);
        if (prop2) {
          tl.fromTo(prop2, { opacity: 0, x: 26 }, { opacity: 1, x: 0, duration: 0.52, ease: "power3.out", clearProps: "transform" }, 0.2);
          triggerShimmer(tl, prop2, 0.46);
        }
        startSlide12Ambient(slide);
      } else {
        tl.fromTo(targets, { opacity: 0, x: 26 }, { opacity: 1, x: 0, duration: 0.5, ease: "power3.out", clearProps: "transform" }, 0);
      }
      return;
    }

    tl.fromTo(targets, { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.42, ease: "power2.out", clearProps: "transform" }, 0);
  }

  function revealAllStepsOnCurrentSlide() {
    const slide = slides[currentSlideIndex];
    if (!slide) return;
    if (currentStepIdx < currentSlideSteps.length) {
      for (let i = currentStepIdx; i < currentSlideSteps.length; i++) {
        currentStepIdx = i + 1;
        revealStepBeat(slide, currentSlideSteps[i]);
      }
      syncFooterStepDots(slide);
    }
  }

  function advanceStepOrSlide() {
    const slide = slides[currentSlideIndex];
    if (stepBuildEnabled && slide && currentStepIdx < currentSlideSteps.length) {
      const nextStepNum = currentSlideSteps[currentStepIdx];
      currentStepIdx += 1;
      revealStepBeat(slide, nextStepNum);
      syncFooterStepDots(slide);
      return;
    }
    nextSlide();
  }

  function retreatStepOrSlide(forceSlide) {
    const slide = slides[currentSlideIndex];
    if (!forceSlide && stepBuildEnabled && slide && currentStepIdx > 0) {
      clearStepTimelines(true);
      currentStepIdx -= 1;
      const stepNum = currentSlideSteps[currentStepIdx];
      slide.querySelectorAll(`[data-step="${stepNum}"]`).forEach((el) => el.classList.add("is-step-hidden"));
      if (currentStepIdx < currentSlideSteps.length && ambientTween) {
        ambientTween.kill();
        ambientTween = null;
      }
      const slideId = slide.dataset.slideId || "";
      if (slideId === "in-pile" && slide.querySelector(`.fig-legend-list[data-step="${stepNum}"]`)) {
        killSlide6DrawerTween(true);
        const figCard = slide.querySelector(".figure-card");
        const legendList = slide.querySelector(".fig-legend-list");
        const rows = legendList ? Array.from(legendList.querySelectorAll(".fig-legend-row")) : [];
        if (figCard && legendList && window.gsap && !prefersReducedMotion && !isStatic) {
          const gsap = window.gsap;
          legendList.classList.remove("is-step-hidden");
          figCard.classList.remove("is-s06-compact");
          const currentCardH = figCard.offsetHeight;
          const currentLegendH = legendList.offsetHeight;
          figCard.classList.add("is-s06-compact");
          const compactCardH = figCard.offsetHeight;
          figCard.classList.remove("is-s06-compact");

          gsap.set(figCard, { alignSelf: "start", height: currentCardH });
          gsap.set(legendList, { height: currentLegendH, marginTop: 12, overflow: "hidden", opacity: 1 });

          const collapseTl = gsap.timeline({
            onComplete: () => {
              figCard.classList.add("is-s06-compact");
              legendList.classList.add("is-step-hidden");
              gsap.set(figCard, { clearProps: "height,alignSelf" });
              gsap.set(legendList, { clearProps: "height,marginTop,overflow,opacity" });
              gsap.set(rows, { clearProps: "opacity,transform,clipPath" });
              if (s06DrawerTween === collapseTl) s06DrawerTween = null;
            },
          });
          s06DrawerTween = collapseTl;
          collapseTl
            .to(rows, { opacity: 0, y: -8, duration: 0.18, stagger: { each: 0.04, from: "end" }, ease: "power2.in" }, 0)
            .to(legendList, { height: 0, marginTop: 0, duration: 0.40, ease: "power2.inOut" }, 0.06)
            .to(figCard, { height: compactCardH, duration: 0.40, ease: "power2.inOut" }, 0.06);
          activeStepTimelines.push(collapseTl);
        } else {
          resetSlide6DrawerState(slide, true);
        }
      }
      if (slideId === "cladding") {
        if (stepNum === 1) {
          const clipRect = slide.querySelector("#s08-plotRevealClip rect");
          if (clipRect) clipRect.setAttribute("width", "0");
          slide.querySelectorAll(".s08-callout").forEach((c) => (c.style.opacity = "0"));
        } else if (stepNum === 2) {
          slide.querySelector(".s08-dbtt-card")?.classList.remove("is-dbtt-pulsing");
        } else if (stepNum === 4) {
          slide.querySelector(".compare-cap-card--ht9")?.classList.remove("is-pulsing");
        }
      }
      if (slideId === "fcci" && stepNum === 2) {
        slide.querySelector(".chain-card--critical")?.classList.remove("is-pulsing");
      }
      syncFooterStepDots(slide);
      return;
    }
    prevSlide({ revealAll: !stepBuildEnabled });
  }

  function toggleStepBuildMode() {
    stepBuildEnabled = !stepBuildEnabled;
    const slide = slides[currentSlideIndex];
    if (!stepBuildEnabled && slide) {
      revealAllStepsOnCurrentSlide();
    }
    if (slide) {
      syncFooterStepDots(slide);
    }
    showToast(stepBuildEnabled ? "Step-Build: ON (S)" : "Step-Build: OFF (S)");
  }

  function showSlide(index, options) {
    const opts = options || {};
    const clamped = Math.max(0, Math.min(slides.length - 1, index));
    const prevIndex = currentSlideIndex;
    const incoming = slides[clamped];
    const outgoing = prevIndex !== clamped ? slides[prevIndex] : null;
    const direction = clamped >= prevIndex ? 1 : -1;

    if (leavingTween) {
      leavingTween.kill();
      leavingTween = null;
    }
    killSlide6DrawerTween(false);
    clearStepTimelines(false);
    if (prevIndex !== clamped) {
      finalizeAllCounters();
    }

    slides.forEach((s) => {
      if (s !== incoming && s !== outgoing) {
        s.classList.remove("is-active", "is-leaving");
        if (window.gsap) window.gsap.set(s, { clearProps: "opacity,x,scale,transform" });
      }
    });

    if (outgoing && window.gsap && !prefersReducedMotion && !isStatic) {
      outgoing.classList.remove("is-active");
      outgoing.classList.add("is-leaving");
      leavingTween = window.gsap.to(outgoing, {
        opacity: 0,
        x: -28 * direction,
        scale: 0.99,
        duration: 0.34,
        ease: "power2.in",
        onComplete: () => {
          outgoing.classList.remove("is-leaving");
          window.gsap.set(outgoing, { clearProps: "opacity,x,scale,transform" });
          leavingTween = null;
        },
      });
    } else if (outgoing) {
      outgoing.classList.remove("is-active", "is-leaving");
    }

    incoming.classList.remove("is-leaving");
    incoming.classList.add("is-active");

    if (outgoing && window.gsap && !prefersReducedMotion && !isStatic) {
      window.gsap.fromTo(
        incoming,
        { opacity: 0, x: 28 * direction, scale: 0.988 },
        {
          opacity: 1,
          x: 0,
          scale: 1,
          duration: 0.46,
          ease: "power3.out",
          onComplete: () => window.gsap.set(incoming, { clearProps: "x,scale,transform" }),
        }
      );
      const incomingFigs = incoming.querySelectorAll(".figure-card");
      if (incomingFigs.length) {
        window.gsap.fromTo(
          incomingFigs,
          { x: 10 * direction },
          { x: 0, duration: 0.56, ease: "power3.out" }
        );
      }
    }

    const isAmberTheme = incoming.classList.contains("theme--amber");
    const isGreenTheme = incoming.classList.contains("theme--green");
    if (viewport) {
      viewport.classList.toggle("is-theme-amber", isAmberTheme);
      viewport.classList.toggle("is-theme-green", isGreenTheme);
    }
    if (stage) {
      stage.classList.toggle("is-theme-amber", isAmberTheme);
      stage.classList.toggle("is-theme-green", isGreenTheme);
    }

    currentSlideIndex = clamped;

    if (progressFill) {
      const pct = ((clamped + 1) / slides.length) * 100;
      if (window.gsap && !prefersReducedMotion && !isStatic) {
        window.gsap.to(progressFill, { width: `${pct}%`, duration: 0.65, ease: "expo.out" });
      } else {
        progressFill.style.width = `${pct}%`;
      }
    }

    window.location.hash = `slide-${clamped + 1}`;
    if (prevIndex !== clamped) {
      clearAllPinnedHighlights();
    }
    const isWaitingSteps = initStepStateForSlide(incoming, Boolean(opts.revealAll));
    playSlideEntrance(incoming, isWaitingSteps);
    syncNotesDrawer();

    if (opts.highlightRef) {
      const refNum = String(opts.highlightRef);
      const triggerHighlight = () => {
        const refEl = incoming.querySelector(`.ref-item[data-ref="${refNum}"]`);
        if (!refEl) return;
        refEl.classList.remove("is-ref-highlight");
        void refEl.offsetWidth;
        refEl.classList.add("is-ref-highlight");
        setTimeout(() => refEl.classList.remove("is-ref-highlight"), 1700);
      };
      if (prevIndex === clamped || prefersReducedMotion || isStatic) {
        triggerHighlight();
      } else {
        setTimeout(triggerHighlight, 480);
      }
    }
  }

  function nextSlide(opts) {
    if (currentSlideIndex < slides.length - 1) showSlide(currentSlideIndex + 1, opts);
  }

  function prevSlide(opts) {
    if (currentSlideIndex > 0) showSlide(currentSlideIndex - 1, opts);
  }

  // ---- Interactive Feature 1: Pointer-Reactive Card Sheen (All Card Classes) ----
  const reactiveSelector = [
    ".mandate-tile",
    ".kpi-card",
    ".bento-card",
    ".decision-box",
    ".col-panel",
    ".pipe-step",
    ".figure-card",
    ".aurora-mini-card",
    ".prop-mini-card",
    ".step-item",
    ".chain-card",
    ".h2h-card",
    ".compare-cap-card",
    ".ref-card",
    ".glossary-col",
    ".bullet-list li"
  ].join(", ");

  document.querySelectorAll(reactiveSelector).forEach((card) => {
    card.classList.add("reactive-card");
    card.addEventListener("mousemove", (e) => {
      const rect = card.getBoundingClientRect();
      card.style.setProperty("--mx", `${e.clientX - rect.left}px`);
      card.style.setProperty("--my", `${e.clientY - rect.top}px`);
    });
  });

  let lastTouchInteractionAt = 0;
  function isRecentTouch() {
    return Date.now() - lastTouchInteractionAt < 700;
  }

  // Mitigation Levers On-Demand Micro-SVG Trigger on Lever Card Hover & Tap
  document.querySelectorAll('.slide[data-slide-id="mitigation"] .bento-card').forEach((card) => {
    let lastPlayed = 0;
    card.addEventListener("mouseenter", () => {
      if (isRecentTouch() || card.classList.contains("is-step-hidden") || prefersReducedMotion) return;
      const now = Date.now();
      if (now - lastPlayed < 1400) return;
      lastPlayed = now;
      playLeverMicroSvg(card);
    });
    card.addEventListener("click", (e) => {
      if (Date.now() - lastTouchSwipeAt < 450) return;
      if (card.classList.contains("is-step-hidden") || prefersReducedMotion) return;
      if (e.target.closest("a, .cite-chip")) return;
      const now = Date.now();
      if (now - lastPlayed < 600) return;
      lastPlayed = now;
      playLeverMicroSvg(card);
    });
  });

  // ---- Interactive Feature 2: 15-Slide Overview Command Grid (G) ----
  function renderOverviewGrid() {
    if (!overviewGrid) return;
    overviewGrid.innerHTML = "";
    slides.forEach((slide, idx) => {
      const tile = document.createElement("div");
      tile.className = `overview-tile${idx === currentSlideIndex ? " is-current" : ""}`;
      const section =
        slide.querySelector(".slide-header__section")?.textContent.trim() ||
        (idx === 0 ? "Cover Title" : `Slide ${idx + 1}`);
      const takeaway =
        slide.querySelector(".slide-header__takeaway")?.textContent.trim() ||
        slide.querySelector(".cover-title")?.textContent.trim() ||
        "";
      tile.innerHTML = `<div class="overview-tile__top"><span>SLIDE ${idx + 1}</span><span>${idx + 1} / ${slides.length}</span></div><div class="overview-tile__section">${section}</div><div class="overview-tile__takeaway">${takeaway}</div>`;
      tile.addEventListener("click", () => {
        closeOverlays();
        showSlide(idx, { revealAll: true });
      });
      overviewGrid.appendChild(tile);
    });
  }

  function toggleOverview(forceState) {
    if (!overviewModal) return;
    const open = typeof forceState === "boolean" ? forceState : !overviewModal.classList.contains("is-open");
    closeOverlays(open ? "overview" : null);
    if (open) {
      renderOverviewGrid();
      overviewModal.classList.add("is-open");
      overviewModal.setAttribute("aria-hidden", "false");
      if (window.gsap) {
        window.gsap.fromTo(".overview-tile", { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.3, stagger: 0.02, ease: "power2.out" });
      }
    }
  }

  // ---- Interactive Feature 3: Click-to-Zoom Q&A Figure Lightbox (Guarded) ----
  function openLightbox(figureCard) {
    if (!lightboxModal || !lightboxStage) return;
    const stageEl = figureCard.querySelector(".figure-card__stage");
    if (!stageEl || stageEl.classList.contains("is-missing")) return;
    const visual = stageEl.querySelector(".s05-flow-board, svg, img");
    if (!visual) return;
    closeOverlays("lightbox");
    lightboxStage.innerHTML = "";
    const clone = visual.cloneNode(true);
    if (clone.tagName === "IMG" && visual.naturalHeight > 0) {
      const targetH = Math.round(Math.min(window.innerHeight * 0.74, visual.naturalHeight * 1.25));
      clone.style.height = `${targetH}px`;
    }
    const cloneClip = clone.querySelector("#s08-plotRevealClip rect");
    if (cloneClip) cloneClip.setAttribute("width", "485");
    clone.querySelectorAll(".s08-callout").forEach((c) => (c.style.opacity = "1"));
    lightboxStage.appendChild(clone);
    if (lightboxCaption) {
      const capEl = figureCard.querySelector(".figure-card__caption");
      if (capEl) {
        const capClone = capEl.cloneNode(true);
        capClone.querySelectorAll(".cite-chip").forEach((chip) => chip.remove());
        lightboxCaption.textContent = capClone.textContent.trim();
      } else {
        lightboxCaption.textContent = "";
      }
    }
    lightboxModal.classList.add("is-open");
    lightboxModal.setAttribute("aria-hidden", "false");
    if (window.gsap) {
      window.gsap.fromTo(".deck-lightbox__card", { opacity: 0, scale: 0.92 }, { opacity: 1, scale: 1, duration: 0.28, ease: "power3.out" });
    }
  }

  let lastTouchSwipeAt = 0;

  document.querySelectorAll(".figure-card").forEach((card) => {
    card.addEventListener("click", (e) => {
      if (Date.now() - lastTouchSwipeAt < 450) return;
      if (e.target.closest(".fig-mini-box, .fig-legend-row, a, .cite-chip")) return;
      openLightbox(card);
    });
  });

  // ---- Interactive Feature 4: Sodium Laser Pointer (L) ----
  let laserX = null;
  let laserY = null;
  if (laserDot && window.gsap) {
    laserX = window.gsap.quickTo(laserDot, "x", { duration: 0.06, ease: "power2.out" });
    laserY = window.gsap.quickTo(laserDot, "y", { duration: 0.06, ease: "power2.out" });
  }
  window.addEventListener("mousemove", (e) => {
    if (!isLaserActive || !laserDot) return;
    if (laserX && laserY) {
      laserX(e.clientX);
      laserY(e.clientY);
    } else {
      laserDot.style.transform = `translate(${e.clientX}px, ${e.clientY}px)`;
    }
  });

  function toggleLaser(forceState) {
    if (!laserDot) return;
    isLaserActive = typeof forceState === "boolean" ? forceState : !isLaserActive;
    laserDot.classList.toggle("is-on", isLaserActive);
    document.body.classList.toggle("laser-active", isLaserActive);
  }

  // ---- Interactive Feature 5: Shortcuts Cheat Sheet (?) & Speaker Notes Drawer (N) ----
  function toggleShortcuts(forceState) {
    if (!shortcutsModal) return;
    const open = typeof forceState === "boolean" ? forceState : !shortcutsModal.classList.contains("is-open");
    closeOverlays(open ? "shortcuts" : null);
    if (open) {
      shortcutsModal.classList.add("is-open");
      shortcutsModal.setAttribute("aria-hidden", "false");
    }
  }

  function loadStoredNotes() {
    try {
      const raw = localStorage.getItem(NOTES_STORAGE_KEY);
      if (!raw) return { ...DEFAULT_SLIDE_NOTES };
      return { ...DEFAULT_SLIDE_NOTES, ...JSON.parse(raw) };
    } catch (_) {
      return { ...DEFAULT_SLIDE_NOTES };
    }
  }

  let slideNotes = loadStoredNotes();

  function getActiveNoteKey() {
    const activeSlide = slides[currentSlideIndex];
    return (activeSlide && activeSlide.dataset.slideId) || String(currentSlideIndex + 1);
  }

  function syncNotesDrawer() {
    const slideNum = currentSlideIndex + 1;
    const noteKey = getActiveNoteKey();
    if (notesSlideLbl) notesSlideLbl.textContent = `Slide ${slideNum} / ${slides.length}`;
    if (notesInput) notesInput.value = slideNotes[noteKey] || slideNotes[slideNum] || "";
  }

  function toggleNotes(forceState) {
    if (!notesPanel) return;
    const open = typeof forceState === "boolean" ? forceState : !notesPanel.classList.contains("is-open");
    notesPanel.classList.toggle("is-open", open);
    notesPanel.setAttribute("aria-hidden", open ? "false" : "true");
    if (open) {
      syncNotesDrawer();
    } else if (notesInput && document.activeElement === notesInput) {
      notesInput.blur();
    }
  }

  notesClose?.addEventListener("click", () => toggleNotes(false));
  notesInput?.addEventListener("input", () => {
    const noteKey = getActiveNoteKey();
    slideNotes[noteKey] = notesInput.value;
    try {
      localStorage.setItem(NOTES_STORAGE_KEY, JSON.stringify(slideNotes));
    } catch (_) {
      // Ignore storage quota errors in restricted file:// contexts
    }
  });

  function closeOverlays(except) {
    if (except !== "overview" && overviewModal) {
      overviewModal.classList.remove("is-open");
      overviewModal.setAttribute("aria-hidden", "true");
    }
    if (except !== "lightbox" && lightboxModal) {
      lightboxModal.classList.remove("is-open");
      lightboxModal.setAttribute("aria-hidden", "true");
    }
    if (except !== "shortcuts" && shortcutsModal) {
      shortcutsModal.classList.remove("is-open");
      shortcutsModal.setAttribute("aria-hidden", "true");
    }
  }

  // ---- Interactive Feature 6: Bidirectional Cross-Highlighting & Q&A Jump Links (Hover + Tap-to-Toggle) ----
  // Slide 3 Bidirectional (Spec Sheet Rows <-> Pin SVG Layers)
  const s03SlideEl = document.querySelector('.slide[data-slide-id="pin-arch"]');
  const s03Layers = document.querySelectorAll(".s03-inline-svg .s03-layer");
  const s03Rows = document.querySelectorAll(".spec-sheet tbody tr[data-pin-target]");
  let pinnedS03Row = null;

  function applyS03RowHighlight(row) {
    if (!row) {
      s03Layers.forEach((layer) => layer.classList.remove("is-dimmed", "is-highlighted"));
      s03Rows.forEach((r) => r.classList.remove("is-cross-lit"));
      return;
    }
    const targets = (row.dataset.pinTarget || "").split(",").map((s) => s.trim()).filter(Boolean);
    s03Layers.forEach((layer) => {
      const match = targets.includes(layer.dataset.pinLayer);
      layer.classList.toggle("is-dimmed", !match);
      layer.classList.toggle("is-highlighted", match);
    });
    s03Rows.forEach((r) => r.classList.toggle("is-cross-lit", r === row));
  }

  s03Rows.forEach((row) => {
    row.addEventListener("mouseenter", () => {
      if (isRecentTouch()) return;
      applyS03RowHighlight(row);
    });
    row.addEventListener("mouseleave", () => {
      if (isRecentTouch()) return;
      applyS03RowHighlight(pinnedS03Row);
    });
    row.addEventListener("click", (e) => {
      if (Date.now() - lastTouchSwipeAt < 450) return;
      e.stopPropagation();
      pinnedS03Row = pinnedS03Row === row ? null : row;
      applyS03RowHighlight(pinnedS03Row);
    });
  });

  s03Layers.forEach((layer) => {
    const layerName = layer.dataset.pinLayer;
    if (!layerName) return;
    layer.addEventListener("mouseenter", () => {
      if (isRecentTouch()) return;
      s03Layers.forEach((other) => {
        const match = other.dataset.pinLayer === layerName;
        other.classList.toggle("is-dimmed", !match);
        other.classList.toggle("is-highlighted", match);
      });
      s03Rows.forEach((row) => {
        const targets = (row.dataset.pinTarget || "").split(",").map((s) => s.trim()).filter(Boolean);
        row.classList.toggle("is-cross-lit", targets.includes(layerName));
      });
    });
    layer.addEventListener("mouseleave", () => {
      if (isRecentTouch()) return;
      applyS03RowHighlight(pinnedS03Row);
    });
  });

  s03SlideEl?.addEventListener("click", (e) => {
    if (pinnedS03Row && !e.target.closest(".spec-sheet")) {
      pinnedS03Row = null;
      applyS03RowHighlight(null);
    }
  });

  // Slide 5 (metallurgy) Cross-Link (Phase Temp Nodes & Isotropy Advantage <-> Interactive Phase Temp Bands)
  const s04SlideEl = document.querySelector('.slide[data-slide-id="metallurgy"]');
  const s04IsoPairs = document.querySelectorAll('.slide[data-slide-id="metallurgy"] [data-phase-link="iso"]');
  const s04IsoCards = document.querySelectorAll('.slide[data-slide-id="metallurgy"] [data-phase-link="iso"]:not(.phase-node)');
  const s04PhaseNodes = document.querySelectorAll('.slide[data-slide-id="metallurgy"] .phase-node[data-phase-band]');
  const s04TempBand = document.getElementById("s04-temp-band");
  const s04TempBandLbl = s04TempBand?.querySelector(".s04-temp-band__lbl");
  const S04_PHASE_BANDS = {
    "1": { top: "48.4%", height: "36.1%", label: "< 617 °C · α-U + δ-UZr₂", green: false },
    "2": { top: "41.0%", height: "7.4%", label: "617–662 °C · α-U + γ₂", green: false },
    "3": { top: "35.8%", height: "5.2%", label: "662–693 °C · β-U + γ₂", green: false },
    "4": { top: "29.7%", height: "6.1%", label: "693–~730 °C · γ₁ + γ₂ Gap", green: false },
    "5": { top: "1.4%", height: "28.3%", label: "> ~730 °C · γ-BCC Single Phase", green: true }
  };
  let pinnedS04Band = null;

  function showSlide4PhaseBand(bandId) {
    if (!s04TempBand) return;
    const cfg = S04_PHASE_BANDS[bandId];
    if (!cfg) {
      s04TempBand.classList.remove("is-visible");
      return;
    }
    s04TempBand.style.top = cfg.top;
    s04TempBand.style.height = cfg.height;
    s04TempBand.classList.toggle("is-green", cfg.green);
    if (s04TempBandLbl) s04TempBandLbl.textContent = cfg.label;
    s04TempBand.classList.add("is-visible");
  }

  function setSlide4IsoLit(active) {
    s04IsoPairs.forEach((el) => el.classList.toggle("is-cross-lit", active));
  }

  function applyS04PhaseState(bandId) {
    showSlide4PhaseBand(bandId);
    setSlide4IsoLit(bandId === "5");
    s04PhaseNodes.forEach((n) => n.classList.toggle("is-touch-active", Boolean(bandId) && n.dataset.phaseBand === bandId));
  }

  s04PhaseNodes.forEach((node) => {
    const bandId = node.dataset.phaseBand;
    node.addEventListener("mouseenter", () => {
      if (isRecentTouch()) return;
      applyS04PhaseState(bandId);
    });
    node.addEventListener("mouseleave", () => {
      if (isRecentTouch()) return;
      applyS04PhaseState(pinnedS04Band);
    });
    node.addEventListener("click", (e) => {
      if (Date.now() - lastTouchSwipeAt < 450) return;
      e.stopPropagation();
      pinnedS04Band = pinnedS04Band === bandId ? null : bandId;
      applyS04PhaseState(pinnedS04Band);
    });
  });

  s04IsoCards.forEach((el) => {
    el.addEventListener("mouseenter", () => {
      if (isRecentTouch()) return;
      applyS04PhaseState("5");
    });
    el.addEventListener("mouseleave", () => {
      if (isRecentTouch()) return;
      applyS04PhaseState(pinnedS04Band);
    });
    el.addEventListener("click", (e) => {
      if (Date.now() - lastTouchSwipeAt < 450) return;
      e.stopPropagation();
      pinnedS04Band = pinnedS04Band === "5" ? null : "5";
      applyS04PhaseState(pinnedS04Band);
    });
  });

  s04SlideEl?.addEventListener("click", (e) => {
    if (pinnedS04Band && !e.target.closest('.phase-node, [data-phase-link="iso"]')) {
      pinnedS04Band = null;
      applyS04PhaseState(null);
    }
  });

  // Footer Slide X / N Click -> Open Overview Command Grid
  document.querySelectorAll(".slide-footer__right").forEach((el) => {
    el.setAttribute("title", `Open ${slides.length}-Slide Overview Grid (G)`);
    el.addEventListener("click", () => toggleOverview(true));
  });

  // ---- Interactive Feature 7: 10-Min Presenter Timer HUD (T / Shift+T) ----
  let timerSeconds = 0;
  let timerRunning = false;
  let timerVisible = false;
  let timerInterval = null;

  function renderPresenterTimer() {
    if (!timerEl) return;
    const mins = Math.floor(timerSeconds / 60);
    const secs = timerSeconds % 60;
    timerEl.textContent = `${String(mins).padStart(2, "0")}:${String(secs).padStart(2, "0")} / 10:00`;
    timerEl.classList.toggle("is-open", timerVisible);
    timerEl.classList.toggle("is-paused", timerVisible && !timerRunning);
    timerEl.classList.toggle("is-warn", timerSeconds >= 480 && timerSeconds < 600);
    timerEl.classList.toggle("is-over", timerSeconds >= 600);
    timerEl.setAttribute("aria-hidden", timerVisible ? "false" : "true");
  }

  function togglePresenterTimer() {
    if (!timerEl) return;
    if (!timerVisible) {
      timerVisible = true;
      timerRunning = true;
      if (!timerInterval) {
        timerInterval = setInterval(() => {
          if (timerRunning) {
            timerSeconds += 1;
            renderPresenterTimer();
          }
        }, 1000);
      }
      renderPresenterTimer();
      showToast("Timer: STARTED (T)");
      return;
    }
    timerRunning = !timerRunning;
    renderPresenterTimer();
    showToast(timerRunning ? "Timer: RESUMED (T)" : "Timer: PAUSED (T)");
  }

  function resetPresenterTimer() {
    if (!timerEl) return;
    if (timerSeconds === 0 && !timerRunning && timerVisible) {
      timerVisible = false;
      renderPresenterTimer();
      showToast("Timer: HIDDEN");
      return;
    }
    timerSeconds = 0;
    timerRunning = false;
    timerVisible = true;
    renderPresenterTimer();
    showToast("Timer: RESET 00:00 (Shift+T)");
  }

  timerEl?.addEventListener("dblclick", () => {
    timerVisible = false;
    timerRunning = false;
    renderPresenterTimer();
    showToast("Timer: HIDDEN");
  });

  // Slide 8 Cross-Link (Row 02 Void Swelling H2H Cards <-> Inline Void Swelling Curves — Hover + Tap-to-Toggle)
  const s08SlideEl = document.querySelector('.slide[data-slide-id="cladding"]');
  const s08CurveGroups = document.querySelectorAll(".s08-inline-svg .s08-curve-group");
  const s08CurveCards = document.querySelectorAll('.slide[data-slide-id="cladding"] .h2h-card[data-curve-target]');
  let pinnedS08Curve = null;

  function applyS08CurveHighlight(targetCurve) {
    if (!targetCurve) {
      s08CurveGroups.forEach((grp) => grp.classList.remove("is-dimmed", "is-highlighted"));
      s08CurveCards.forEach((c) => c.classList.remove("is-touch-active"));
      return;
    }
    s08CurveGroups.forEach((grp) => {
      const match = grp.dataset.curve === targetCurve;
      grp.classList.toggle("is-dimmed", !match);
      grp.classList.toggle("is-highlighted", match);
    });
    s08CurveCards.forEach((c) => c.classList.toggle("is-touch-active", c.dataset.curveTarget === targetCurve));
  }

  s08CurveCards.forEach((card) => {
    const targetCurve = card.dataset.curveTarget;
    card.addEventListener("mouseenter", () => {
      if (isRecentTouch()) return;
      applyS08CurveHighlight(targetCurve);
    });
    card.addEventListener("mouseleave", () => {
      if (isRecentTouch()) return;
      applyS08CurveHighlight(pinnedS08Curve);
    });
    card.addEventListener("click", (e) => {
      if (Date.now() - lastTouchSwipeAt < 450) return;
      if (card.classList.contains("is-step-hidden")) return;
      e.stopPropagation();
      pinnedS08Curve = pinnedS08Curve === targetCurve ? null : targetCurve;
      applyS08CurveHighlight(pinnedS08Curve);
    });
  });

  s08SlideEl?.addEventListener("click", (e) => {
    if (pinnedS08Curve && !e.target.closest(".h2h-card[data-curve-target]")) {
      pinnedS08Curve = null;
      applyS08CurveHighlight(null);
    }
  });

  // Trade-Off Table Click-Only Row Focus & Column Spotlight (Zero Hover Highlight)
  const tradeTable = document.querySelector(".tradeoff-table");
  const tradeoffSlideEl = document.querySelector('.slide[data-slide-id="tradeoff"]');
  let pinnedColIndex = null;
  function applyTableColFocus(colIndex) {
    if (!tradeTable) return;
    const allCells = tradeTable.querySelectorAll("th, td");
    if (colIndex === null || colIndex === undefined) {
      tradeTable.classList.remove("has-col-focus");
      allCells.forEach((c) => c.classList.remove("is-col-active", "is-col-dim"));
      return;
    }
    tradeTable.classList.add("has-col-focus");
    tradeTable.querySelectorAll("tr").forEach((tr) => {
      Array.from(tr.children).forEach((cell, idx) => {
        cell.classList.toggle("is-col-active", idx === colIndex);
        cell.classList.toggle("is-col-dim", idx !== colIndex);
      });
    });
  }
  function clearTradeTableFocus() {
    if (!tradeTable) return;
    tradeTable.querySelectorAll("tbody tr.is-pinned").forEach((r) => r.classList.remove("is-pinned"));
    tradeTable.classList.remove("has-pinned");
    pinnedColIndex = null;
    applyTableColFocus(null);
  }
  if (tradeTable) {
    const tRows = tradeTable.querySelectorAll("tbody tr");
    const tHeads = tradeTable.querySelectorAll("thead th");
    tRows.forEach((row) => {
      row.addEventListener("click", (e) => {
        e.stopPropagation();
        const wasPinned = row.classList.contains("is-pinned");
        if (!e.shiftKey) {
          tRows.forEach((r) => r.classList.remove("is-pinned"));
        }
        if (!wasPinned || e.shiftKey) {
          row.classList.toggle("is-pinned", !wasPinned);
        }
        tradeTable.classList.toggle("has-pinned", tradeTable.querySelectorAll("tbody tr.is-pinned").length > 0);
      });
    });
    tHeads.forEach((th, colIdx) => {
      th.addEventListener("click", (e) => {
        e.stopPropagation();
        pinnedColIndex = pinnedColIndex === colIdx ? null : colIdx;
        applyTableColFocus(pinnedColIndex);
      });
    });
    tradeoffSlideEl?.addEventListener("click", (e) => {
      if (!e.target.closest(".tradeoff-table")) {
        clearTradeTableFocus();
      }
    });
  }

  // Slide 11 (roadmap) Bidirectional Stage Highlighting (Roadmap SVG <-> Decision Cards — Hover + Tap-to-Toggle)
  const s12SlideEl = document.querySelector('.slide[data-slide-id="roadmap"]');
  const s12Blocks = document.querySelectorAll(".s12-inline-svg .s12-block[data-stage]");
  const s12Cards = document.querySelectorAll(".decision-box[data-stage]");
  let pinnedS12Stage = null;

  function linkStage(stageId, active) {
    s12Blocks.forEach((b) => {
      const match = b.dataset.stage === stageId;
      b.classList.toggle("is-dimmed", active && !match);
      b.classList.toggle("is-highlighted", active && match);
    });
    s12Cards.forEach((c) => {
      c.classList.toggle("is-linked", active && c.dataset.stage === stageId);
    });
  }
  s12Blocks.forEach((b) => {
    b.addEventListener("mouseenter", () => {
      if (isRecentTouch()) return;
      linkStage(b.dataset.stage, true);
    });
    b.addEventListener("mouseleave", () => {
      if (isRecentTouch()) return;
      linkStage(pinnedS12Stage, Boolean(pinnedS12Stage));
    });
  });
  s12Cards.forEach((c) => {
    const stageId = c.dataset.stage;
    c.addEventListener("mouseenter", () => {
      if (isRecentTouch()) return;
      linkStage(stageId, true);
    });
    c.addEventListener("mouseleave", () => {
      if (isRecentTouch()) return;
      linkStage(pinnedS12Stage, Boolean(pinnedS12Stage));
    });
    c.addEventListener("click", (e) => {
      if (Date.now() - lastTouchSwipeAt < 450) return;
      if (c.classList.contains("is-step-hidden")) return;
      e.stopPropagation();
      pinnedS12Stage = pinnedS12Stage === stageId ? null : stageId;
      linkStage(pinnedS12Stage, Boolean(pinnedS12Stage));
    });
  });

  s12SlideEl?.addEventListener("click", (e) => {
    if (pinnedS12Stage && !e.target.closest(".decision-box[data-stage]")) {
      pinnedS12Stage = null;
      linkStage(null, false);
    }
  });

  function hasAnyPinnedHighlight() {
    const hasTablePin = Boolean(
      tradeTable && (tradeTable.classList.contains("has-pinned") || tradeTable.classList.contains("has-col-focus"))
    );
    return Boolean(pinnedS03Row || pinnedS04Band || pinnedS08Curve || pinnedS12Stage || hasTablePin);
  }

  function clearAllPinnedHighlights() {
    if (pinnedS03Row) {
      pinnedS03Row = null;
      applyS03RowHighlight(null);
    }
    if (pinnedS04Band) {
      pinnedS04Band = null;
      applyS04PhaseState(null);
    }
    if (pinnedS08Curve) {
      pinnedS08Curve = null;
      applyS08CurveHighlight(null);
    }
    if (pinnedS12Stage) {
      pinnedS12Stage = null;
      linkStage(null, false);
    }
    clearTradeTableFocus();
  }

  // Slide 14 Clickable Q&A Reference Slide Tags
  document.querySelectorAll(".ref-slide-tag[data-jump-slide]").forEach((tag) => {
    const jump = () => {
      const target = parseInt(tag.dataset.jumpSlide, 10);
      if (!Number.isNaN(target) && target >= 1 && target <= slides.length) {
        closeOverlays();
        showSlide(target - 1, { revealAll: true });
      }
    };
    tag.addEventListener("click", jump);
    tag.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        jump();
      }
    });
  });

  // Bidirectional Source Citation Chips (Slides 2-12 -> References Slide + ~1.5s Pulse)
  const refSlideIdx = slides.findIndex((s) => s.querySelector(".ref-grid-2"));
  document.querySelectorAll(".cite-chip[data-jump-ref]").forEach((chip) => {
    const jumpRef = (e) => {
      e.stopPropagation();
      const refNum = chip.dataset.jumpRef;
      if (!refNum || refSlideIdx < 0) return;
      closeOverlays();
      showSlide(refSlideIdx, { revealAll: true, highlightRef: refNum });
    };
    chip.addEventListener("click", jumpRef);
    chip.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        jumpRef(e);
      }
    });
  });

  lightboxClose?.addEventListener("click", () => closeOverlays());
  lightboxModal?.addEventListener("click", (e) => {
    if (e.target === lightboxModal) closeOverlays();
  });
  shortcutsModal?.addEventListener("click", (e) => {
    if (e.target === shortcutsModal) closeOverlays();
  });

  const handleFullscreenScale = () => {
    syncFullscreenState();
    requestAnimationFrame(syncFullscreenState);
    setTimeout(syncFullscreenState, 120);
  };
  window.addEventListener("resize", syncFullscreenState);
  window.addEventListener("orientationchange", handleFullscreenScale);
  document.addEventListener("fullscreenchange", handleFullscreenScale);
  document.addEventListener("webkitfullscreenchange", handleFullscreenScale);
  if (fsMediaQuery.addEventListener) {
    fsMediaQuery.addEventListener("change", handleFullscreenScale);
  }

  let altDigitBuffer = "";

  function commitAltDigitJump() {
    if (!altDigitBuffer) return;
    const targetNum = parseInt(altDigitBuffer, 10);
    altDigitBuffer = "";
    if (targetNum >= 1 && targetNum <= slides.length) {
      closeOverlays();
      showSlide(targetNum - 1, { revealAll: true });
    }
  }

  window.addEventListener("blur", () => {
    altDigitBuffer = "";
  });

  window.addEventListener("keyup", (e) => {
    if (e.key === "Alt") {
      commitAltDigitJump();
    }
  });

  window.addEventListener("keydown", (e) => {
    // Guard: never hijack typing inside Speaker Notes textarea / inputs
    if (e.target && (e.target.tagName === "TEXTAREA" || e.target.tagName === "INPUT" || e.target.isContentEditable)) {
      if (e.key === "Escape") {
        toggleNotes(false);
      }
      return;
    }

    if (e.altKey && /^[0-9]$/.test(e.key)) {
      e.preventDefault();
      altDigitBuffer += e.key;
      return;
    }
    if (e.key === "Escape") {
      altDigitBuffer = "";
      if (isLaserActive) toggleLaser(false);
      if (notesPanel?.classList.contains("is-open")) toggleNotes(false);
      clearAllPinnedHighlights();
      closeOverlays();
      return;
    }
    if (["ArrowRight", "ArrowDown", " ", "PageDown"].includes(e.key)) {
      e.preventDefault();
      closeOverlays();
      advanceStepOrSlide();
    } else if (["ArrowLeft", "ArrowUp", "PageUp"].includes(e.key)) {
      e.preventDefault();
      closeOverlays();
      retreatStepOrSlide(e.shiftKey);
    } else if (e.key === "Home") {
      e.preventDefault();
      closeOverlays();
      showSlide(0, { revealAll: true });
    } else if (e.key === "End") {
      e.preventDefault();
      closeOverlays();
      showSlide(slides.length - 1, { revealAll: true });
    } else if (e.key.toLowerCase() === "s") {
      e.preventDefault();
      toggleStepBuildMode();
    } else if (e.key.toLowerCase() === "a") {
      e.preventDefault();
      revealAllStepsOnCurrentSlide();
    } else if (e.key.toLowerCase() === "t") {
      e.preventDefault();
      if (e.shiftKey) {
        resetPresenterTimer();
      } else {
        togglePresenterTimer();
      }
    } else if (e.key.toLowerCase() === "n") {
      e.preventDefault();
      toggleNotes();
    } else if (e.key.toLowerCase() === "g") {
      e.preventDefault();
      toggleOverview();
    } else if (e.key.toLowerCase() === "l") {
      e.preventDefault();
      toggleLaser();
    } else if (e.key === "?" || (e.shiftKey && e.key === "/")) {
      e.preventDefault();
      toggleShortcuts();
    } else if (e.key.toLowerCase() === "f") {
      if (!document.fullscreenElement) {
        document.documentElement.requestFullscreen?.();
      } else {
        document.exitFullscreen?.();
      }
    } else if (/^[1-9]$/.test(e.key)) {
      closeOverlays();
      showSlide(parseInt(e.key, 10) - 1, { revealAll: true });
    }
  });

  // ---- Interactive Feature 6: Touch Swipe & Tap Navigation (Mobile / Tablet) ----
  const TOUCH_INTERACTIVE_SELECTOR = [
    "a",
    "button",
    "input",
    "textarea",
    ".figure-card",
    ".cite-chip",
    ".ref-slide-tag",
    ".slide-footer__right",
    ".tradeoff-table",
    ".spec-sheet",
    ".phase-node",
    "[data-phase-link]",
    ".h2h-card[data-curve-target]",
    ".bento-card",
    ".decision-box[data-stage]",
    ".s05-flow-board",
    ".deck-overview",
    ".deck-lightbox",
    ".deck-shortcuts",
    ".deck-notes",
    ".deck-timer"
  ].join(", ");

  function hasOpenOverlay() {
    return Boolean(
      overviewModal?.classList.contains("is-open") ||
      lightboxModal?.classList.contains("is-open") ||
      shortcutsModal?.classList.contains("is-open") ||
      notesPanel?.classList.contains("is-open")
    );
  }

  let touchState = null;

  document.addEventListener(
    "touchstart",
    (e) => {
      lastTouchInteractionAt = Date.now();
      if (e.touches.length !== 1) {
        touchState = null;
        return;
      }
      const t = e.touches[0];
      touchState = {
        startX: t.clientX,
        startY: t.clientY,
        lastX: t.clientX,
        lastY: t.clientY,
        startTime: Date.now(),
        target: e.target,
        multiTouch: false,
        horizontalLock: false
      };
    },
    { passive: true }
  );

  document.addEventListener(
    "touchmove",
    (e) => {
      if (!touchState) return;
      if (e.touches.length > 1) {
        touchState.multiTouch = true;
        return;
      }
      const t = e.touches[0];
      touchState.lastX = t.clientX;
      touchState.lastY = t.clientY;
      if (!hasOpenOverlay()) {
        const dx = t.clientX - touchState.startX;
        const dy = t.clientY - touchState.startY;
        if (!touchState.horizontalLock && Math.abs(dx) > 10 && Math.abs(dx) > Math.abs(dy) * 1.15) {
          touchState.horizontalLock = true;
        }
        if (touchState.horizontalLock && e.cancelable) {
          e.preventDefault();
        }
      }
    },
    { passive: false }
  );

  document.addEventListener(
    "touchend",
    (e) => {
      lastTouchInteractionAt = Date.now();
      if (!touchState || touchState.multiTouch || e.changedTouches.length !== 1) {
        touchState = null;
        return;
      }
      const t = e.changedTouches[0];
      const dx = t.clientX - touchState.startX;
      const dy = t.clientY - touchState.startY;
      const dt = Date.now() - touchState.startTime;
      const target = touchState.target;
      touchState = null;

      if (hasOpenOverlay()) {
        // Swipe down inside Figure Lightbox closes it smoothly
        if (
          lightboxModal?.classList.contains("is-open") &&
          dy > 60 &&
          Math.abs(dy) > Math.abs(dx) * 1.35 &&
          dt < 750
        ) {
          closeOverlays();
        }
        return;
      }

      // Horizontal swipe anywhere on slide advances/retreats step or slide
      if (Math.abs(dx) >= 32 && Math.abs(dx) > Math.abs(dy) * 1.2 && dt < 1400) {
        lastTouchSwipeAt = Date.now();
        if (dx < 0) {
          advanceStepOrSlide();
        } else {
          retreatStepOrSlide(false);
        }
        return;
      }

      // Quick tap on non-interactive areas (anywhere on Slide 1 cover; left/right 35% on Slides 2-14)
      if (Math.abs(dx) < 14 && Math.abs(dy) < 14 && dt < 360) {
        if (target && target.closest && target.closest(TOUCH_INTERACTIVE_SELECTOR)) {
          return;
        }
        if (hasAnyPinnedHighlight()) {
          clearAllPinnedHighlights();
          return;
        }
        const vw = window.innerWidth || document.documentElement.clientWidth;
        if (currentSlideIndex === 0) {
          advanceStepOrSlide();
        } else if (t.clientX >= vw * 0.65) {
          advanceStepOrSlide();
        } else if (t.clientX <= vw * 0.35) {
          retreatStepOrSlide(false);
        }
      }
    },
    { passive: true }
  );

  document.addEventListener(
    "touchcancel",
    () => {
      touchState = null;
    },
    { passive: true }
  );

  if (window.visualViewport) {
    window.visualViewport.addEventListener("resize", () => {
      if (window.visualViewport.scale <= 1.02) {
        syncFullscreenState();
      }
    });
  }

  const hashMatch = window.location.hash.match(/^#slide-(\d+)$/);
  const initialIndex = hashMatch ? parseInt(hashMatch[1], 10) - 1 : 0;
  syncFullscreenState();
  showSlide(initialIndex, { revealAll: isStatic });
})();
