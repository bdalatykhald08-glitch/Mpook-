import { apiRequest, extractItems } from "./api.js";
import { escapeHtml, initLayout, setStatus } from "./ui.js";

initLayout("profile");

const listEl = document.getElementById("profile-list");
const statusEl = document.getElementById("status");

async function loadProfiles() {
  try {
    const data = await apiRequest("/profiles/");
    const { items } = extractItems(data);

    if (!items.length) {
      listEl.innerHTML = `<div class="card">لا توجد ملفات شخصية متاحة.</div>`;
      return;
    }

    listEl.innerHTML = items
      .map(
        (p) => `
          <article class="card">
            <h3 class="bidi">${escapeHtml(p.username || p.name || `ملف #${p.id}`)}</h3>
            <p class="bidi">${escapeHtml(p.bio || p.about || "")}</p>
          </article>
        `
      )
      .join("");
  } catch (err) {
    setStatus(statusEl, `تعذر تحميل الملف الشخصي: ${err.message}`, "error");
  }
}

loadProfiles();
