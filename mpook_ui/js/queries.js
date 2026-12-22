import { apiRequest, extractItems } from "./api.js";
import { escapeHtml, initLayout, setStatus } from "./ui.js";
import { getToken } from "./auth.js";

initLayout("queries");

const formEl = document.getElementById("query-form");
const submitBtn = document.getElementById("submit-btn");
const statusEl = document.getElementById("status");
const listEl = document.getElementById("queries-list");
const prevBtn = document.getElementById("prev-btn");
const nextBtn = document.getElementById("next-btn");
const pageInfoEl = document.getElementById("page-info");

let nextUrl = null;
let prevUrl = null;

function renderQueries(items) {
  if (!items.length) {
    listEl.innerHTML = `<div class="card">لا توجد استفسارات حالياً.</div>`;
    return;
  }

  listEl.innerHTML = items
    .map((q) => {
      const title = q.title || `استفسار #${q.id}`;
      const body = q.bug_text || q.description || q.content || "";
      const tags = Array.isArray(q.tags) ? q.tags : [];
      return `
        <article class="card">
          <h3 class="bidi">${escapeHtml(title)}</h3>
          <p class="bidi">${escapeHtml(body)}</p>
          <div class="meta">
            ${tags.map((t) => `<span class="tag">${escapeHtml(t.name || t)}</span>`).join("")}
          </div>
        </article>
      `;
    })
    .join("");
}

async function loadQueries(endpoint = "/queries/") {
  try {
    const data = await apiRequest(endpoint);
    const { items, count, next, previous } = extractItems(data);
    nextUrl = next;
    prevUrl = previous;
    pageInfoEl.textContent = `الإجمالي: ${count}`;
    prevBtn.disabled = !prevUrl;
    nextBtn.disabled = !nextUrl;
    renderQueries(items);
  } catch (err) {
    setStatus(statusEl, `تعذر تحميل الاستفسارات: ${err.message}`, "error");
  }
}

formEl?.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (!getToken()) {
    setStatus(statusEl, "يلزم تسجيل الدخول أولاً لإرسال استفسار (401).", "error");
    return;
  }

  const title = document.getElementById("title").value.trim();
  const bugText = document.getElementById("bug_text").value.trim();

  submitBtn.disabled = true;
  setStatus(statusEl, "جاري إرسال الاستفسار...", "ok");

  try {
    await apiRequest("/queries/", {
      method: "POST",
      body: JSON.stringify({ title, bug_text: bugText }),
    });
    formEl.reset();
    setStatus(statusEl, "تمت إضافة الاستفسار بنجاح.", "ok");
    await loadQueries("/queries/");
  } catch (err) {
    const hint = err.status === 401 ? " — سجّل الدخول من صفحة تسجيل الدخول." : "";
    setStatus(statusEl, `فشل الإضافة (${err.status || ""}): ${err.message}${hint}`, "error");
  } finally {
    submitBtn.disabled = false;
  }
});

prevBtn?.addEventListener("click", () => prevUrl && loadQueries(prevUrl));
nextBtn?.addEventListener("click", () => nextUrl && loadQueries(nextUrl));

loadQueries();
