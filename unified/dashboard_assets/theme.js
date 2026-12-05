(() => {
  "use strict";
  const key = "keiba.research.theme.v1";
  const root = document.documentElement;
  const valid = mode => ["auto", "light", "dark"].includes(mode);
  const apply = mode => {
    if (mode === "auto") root.removeAttribute("data-theme");
    else root.setAttribute("data-theme", mode);
    for (const name of ["light", "dark"]) {
      document.getElementById("theme-" + name).media =
        mode === "auto" ? "(prefers-color-scheme: " + name + ")" : mode === name ? "all" : "not all";
    }
  };
  let mode = "auto";
  try { const stored = localStorage.getItem(key); if (valid(stored)) mode = stored; } catch (_) {}
  apply(mode);
  document.addEventListener("DOMContentLoaded", () => {
    const select = document.getElementById("theme-mode");
    select.value = mode;
    document.getElementById("theme-control").hidden = false;
    select.addEventListener("change", () => {
      if (!valid(select.value)) return;
      apply(select.value);
      try { localStorage.setItem(key, select.value); } catch (_) {}
    });
  });
})();
