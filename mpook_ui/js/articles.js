import { apiRequest, extractItems } from "./api.js";
import { escapeHtml, initLayout, setStatus } from "./ui.js";

initLayout("articles");

const listEl = document.getElementById("articles-list");
const statusEl = document.getElementById("status");
const blogId = new URLSearchParams(window.location.search).get("blog");

async function loadArticles() {
  try {
    const data = await apiRequest("/blogs/");
    const { items: blogs } = extractItems(data);
    const filtered = blogId ? blogs.filter((b) => String(b.id) === blogId) : blogs;

    const articles = filtered.flatMap((b) =>
      (b.blog_article || []).map((a) => ({
        ...a,
        blogTitle: b.title || `مدونة #${b.id}`,
      }))
    );

    if (!articles.length) {
      listEl.innerHTML = `<div class="card">لا توجد مقالات مطابقة.</div>`;
      return;
    }

    listEl.innerHTML = articles
      .map(
        (a) => `
          <article class="card">
            <h3 class="bidi">${escapeHtml(a.title || `مقال #${a.id}`)}</h3>
            <div class="meta"><span class="tag">${escapeHtml(a.blogTitle)}</span></div>
            <p class="bidi">${escapeHtml(a.content || a.body || "")}</p>
          </article>
        `
      )
      .join("");
  } catch (err) {
    setStatus(statusEl, `تعذر تحميل المقالات: ${err.message}`, "error");
  }
}

loadArticles();
