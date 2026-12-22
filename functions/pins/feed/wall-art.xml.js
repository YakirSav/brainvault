// RSS feed for Pinterest auto-publish (board "Printable Wall Art").
// Items come from /pins/feed/queue_wall_art.json; an item appears only once its date has come,
// so pins go out one by one on their planned days. Pinterest reads the feed and makes the pins.
export async function onRequest(context) {
  const q = await context.env.ASSETS.fetch(new URL("/pins/feed/queue_wall_art.json", context.request.url));
  const items = (await q.json()).filter(i => new Date(i.date) <= new Date());
  const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  const body = items.reverse().map(i => `  <item>
    <title>${esc(i.title)}</title>
    <link>${esc(i.link)}</link>
    <guid isPermaLink="false">${esc(i.guid)}</guid>
    <pubDate>${new Date(i.date).toUTCString()}</pubDate>
    <description>${esc(i.desc)}</description>
    <enclosure url="${esc(i.img)}" type="image/jpeg" length="0"/>
    <media:content url="${esc(i.img)}" medium="image" type="image/jpeg"/>
  </item>`).join("\n");
  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/">
<channel>
  <title>BrainVault Publications - Printable Wall Art</title>
  <link>https://brainvaultbooks.com/art/</link>
  <description>Printable vintage wall art from BrainVault Publications.</description>
  <language>en-us</language>
${body}
</channel>
</rss>`;
  return new Response(xml, { headers: { "Content-Type": "application/rss+xml; charset=utf-8", "Cache-Control": "public, max-age=900" } });
}
