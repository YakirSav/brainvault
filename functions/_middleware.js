// Permanent redirect from the old pages.dev address to the main domain (preview aliases are left alone).
export async function onRequest(context) {
  const url = new URL(context.request.url);
  if (url.hostname === "brainvaultbooks.pages.dev" || url.hostname === "www.brainvaultbooks.com") {
    url.hostname = "brainvaultbooks.com"; url.protocol = "https:"; url.port = "";
    return new Response(null, { status: 301, headers: { Location: url.toString(), "Cache-Control": "public, max-age=86400" } });
  }
  // The legal pages live in folders (/privacy/ etc.). Send the no-slash address there too,
  // so Google stops treating /privacy and /privacy/ as two copies of one page.
  if (url.pathname === "/privacy" || url.pathname === "/terms" || url.pathname === "/accessibility") {
    url.pathname += "/";
    return new Response(null, { status: 301, headers: { Location: url.toString(), "Cache-Control": "public, max-age=86400" } });
  }
  return context.next();
}
