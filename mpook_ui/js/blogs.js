import { apiRequest, extractItems } from "./api.js";
import { escapeHtml, initLayout, setStatus } from "./ui.js";

initLayout("blogs");

const listEl = document.getElementById("blogs-list");
const statusEl = document.getElementById("status");

async function loadBlogs() {
  try {
    const data = await apiRequest("/blogs/");
    const { items } = extractItems(data);

    if (!items.length) {
      listEl.innerHTML = `<div class="card">لا توجد مدونات منشورة.</div>`;
      return;
    }

    listEl.innerHTML = items
      .map((b) => {
        const count = Array.isArray(b.blog_article) ? b.blog_article.length : 0;
        return `
          <article class="card">
            <h3 class="bidi">${escapeHtml(b.title || `مدونة #${b.id}`)}</h3>
            <p class="bidi">${escapeHtml(b.description || b.summary || "")}</p>
            <div class="meta">
              <span class="tag">عدد المقالات: ${count}</span>
              <a href="articles.html?blog=${b.id}">فتح المقالات</a>
            </div>
          </article>
        `;
      })
      .join("");
  } catch (err) {
    setStatus(statusEl, `تعذر تحميل المدونة: ${err.message}`, "error");
  }
}

loadBlogs();
