import { clearTokens, getToken } from "./auth.js";

export function setStatus(el, message, type = "ok") {
  if (!el) return;
  if (!message) {
    el.textContent = "";
    el.className = "status";
    return;
  }
  el.textContent = message;
  el.className = `status show ${type}`;
}

export function escapeHtml(value = "") {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

export function initLayout(activePage) {
  document.querySelectorAll(".nav-links a").forEach((link) => {
    if (link.dataset.page === activePage) {
      link.classList.add("active");
    }
  });

  const authBadge = document.getElementById("auth-badge");
  const logoutBtn = document.getElementById("logout-btn");
  const loggedIn = Boolean(getToken());

  if (authBadge) {
    authBadge.textContent = loggedIn ? "مسجّل الدخول (JWT)" : "وضع القراءة فقط";
    authBadge.className = loggedIn ? "badge auth" : "badge";
  }

  if (logoutBtn) {
    logoutBtn.style.display = loggedIn ? "inline-block" : "none";
    logoutBtn.addEventListener("click", () => {
      clearTokens();
      window.location.href = "login.html";
    });
  }
}
