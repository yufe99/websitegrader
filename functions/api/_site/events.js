const EVENT_NAME_RE = /^[a-z][a-z0-9_]{1,39}$/;
const RESERVED_EVENT_NAMES = new Set([
  "checkout_started",
  "checkout_completed",
  "purchase",
  "refund",
  "paid_task",
]);

function json(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: {
      "content-type": "application/json; charset=utf-8",
      "cache-control": "no-store",
    },
  });
}

function isPlainObject(value) {
  return value !== null && typeof value === "object" && !Array.isArray(value);
}

function boundedString(value, maxLength) {
  return typeof value === "string" && value.length > 0 && value.length <= maxLength;
}

function sanitizePath(value) {
  if (!boundedString(value, 512)) return null;
  try {
    const url = new URL(value, "https://site.invalid");
    if (url.origin !== "https://site.invalid") return null;
    return `${url.pathname}${url.search}${url.hash}`;
  } catch {
    return null;
  }
}

function sanitizeProps(value) {
  if (value === undefined) return {};
  if (!isPlainObject(value)) return null;
  if (Object.keys(value).length > 20) return null;\n
  const props = {};
  for (const [key, item] of Object.entries(value)) {
    if (!/^[a-z][a-z0-9_.-]{0,39}$/.test(key)) return null;
    if (item === null || typeof item === "undefined") continue;

    if (typeof item === "string") {
      if (item.length > 200) return null;
      props[key] = item;
    } else if (typeof item === "boolean") {
      props[key] = item;
    } else if (typeof item === "number") {
      if (!Number.isFinite(item)) return null;
      props[key] = item;
    } else {
      return null;
    }
  }
  return props;
}

export async function onRequestPost({ request }) {
  let body;
  try {
    body = await request.json();
  } catch {
    return json({ error: "invalid_json" }, 400);
  }

  if (!isPlainObject(body)) return json({ error: "invalid_payload" }, 400);

  const name = typeof body.name === "string" ? body.name : "";
  if (!EVENT_NAME_RE.test(name)) return json({ error: "invalid_event_name" }, 400);
  if (RESERVED_EVENT_NAMES.has(name)) return json({ error: "reserved_event_name" }, 400);

  const path = sanitizePath(body.path);
  if (!path) return json({ error: "invalid_path" }, 400);

  const props = sanitizeProps(body.props);
  if (!props) return json({ error: "invalid_props" }, 400);

  const sid = typeof body.sid === "string" ? body.sid : "";
  if (!/^$|^[0-9a-f]{16}$/.test(sid)) return json({ error: "invalid_sid" }, 400);

  return json({ ok: true }, 202);
}
