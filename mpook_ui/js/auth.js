import { TOKEN_URL, TOKEN_KEY, REFRESH_KEY } from "./config.js";

export function getToken() {
  return localStorage.getItem(TOKEN_KEY);
}

export function saveTokens({ access, refresh }) {
  if (access) localStorage.setItem(TOKEN_KEY, access);
  if (refresh) localStorage.setItem(REFRESH_KEY, refresh);
}

export function clearTokens() {
  localStorage.removeItem(TOKEN_KEY);
  localStorage.removeItem(REFRESH_KEY);
}

export async function loginWithCredentials(username, password) {
  const res = await fetch(TOKEN_URL, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, password }),
  });

  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    throw new Error(data.detail || "بيانات الدخول غير صحيحة");
  }

  const access = data.access || data.token;
  if (!access) {
    throw new Error("لم يتم العثور على توكن في الاستجابة");
  }

  saveTokens({ access, refresh: data.refresh });
  return access;
}
