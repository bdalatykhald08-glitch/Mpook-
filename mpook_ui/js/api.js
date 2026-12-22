import { API_BASE_URL } from "./config.js";
import { getToken } from "./auth.js";

export async function apiRequest(endpoint, options = {}) {
  const token = getToken();
  const headers = {
    "Content-Type": "application/json",
    ...(options.headers || {}),
  };

  if (token) {
    headers["Authorization"] = `Bearer ${token}`;
  }

  const url = endpoint.startsWith("http") ? endpoint : `${API_BASE_URL}${endpoint}`;
  const res = await fetch(url, { ...options, headers });

  if (res.status === 204) return null;

  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    const message =
      data.detail ||
      (Object.keys(data).length ? JSON.stringify(data) : `خطأ (${res.status})`);
    const err = new Error(message);
    err.status = res.status;
    throw err;
  }

  return data;
}

export function extractItems(data) {
  if (Array.isArray(data)) {
    return { items: data, count: data.length, next: null, previous: null };
  }
  return {
    items: data.results || [],
    count: data.count ?? (data.results ? data.results.length : 0),
    next: data.next || null,
    previous: data.previous || null,
  };
}
