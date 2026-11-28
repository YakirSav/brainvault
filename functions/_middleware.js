// Permanent redirect from the old pages.dev address to the main domain (preview aliases are left alone).
export async function onRequest(context) {
  const url = new URL(context.request.url);
  if (url.hostname === "brainvaultbooks.pages.dev" || url.hostname === "www.brainvaultbooks.com") {
    url.hostname = "brainvaultbooks.com"; url.protocol = "https:"; url.port = "";
    return new Response(null, { status: 301, headers: { Location: url.toString(), "Cache-Control": "public, max-age=86400" } });
  }
  return context.next();
}
