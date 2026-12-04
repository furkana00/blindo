// Blindo · 1x1 widget (Scriptable, iOS)
// Ana ekran: Küçük widget · Kilit ekranı: Yuvarlak (accessoryCircular)
// Günün dilimine göre (sabah/öğle/akşam/gece) rastgele göz bağlı taş + meydan okuma.
const BASE = "https://furkana00.github.io/blindo/";
const fm = FileManager.local();
const dir = fm.joinPath(fm.cacheDirectory(), "blindo-widget");
if (!fm.fileExists(dir)) fm.createDirectory(dir, true);

async function getJSON(path) {
  const f = fm.joinPath(dir, "data.json");
  try { const j = await new Request(BASE + path).loadJSON(); fm.writeString(f, JSON.stringify(j)); return j; }
  catch (e) { return JSON.parse(fm.readString(f)); }
}
async function getImage(path) {
  const f = fm.joinPath(dir, path.replace(/\//g, "_"));
  if (fm.fileExists(f)) return fm.readImage(f);
  const img = await new Request(BASE + path).loadImage();
  fm.writeImage(f, img); return img;
}
function hash(s){let h=2166136261;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)}return h>>>0}
function pick(data, d) {
  const hr = d.getHours(), s = data.slots.find(x => hr >= x.from && hr < x.to);
  const h = hash(d.getFullYear()+"-"+(d.getMonth()+1)+"-"+d.getDate()+"-"+s.from), msgs = data.messages[s.id];
  const piece = data.pieces[h % data.pieces.length], next = new Date(d); next.setHours(s.to, 0, 0, 0);
  return { msg: msgs[(h >>> 8) % msgs.length], icon: "widget/icons/"+s.id+"-"+piece+".png",
           card: "widget/kart/"+s.id+"-"+piece+".png", next };
}

const data = await getJSON("widget/data.json");
const p = pick(data, new Date());
const fam = config.widgetFamily || "small";
const w = new ListWidget();
w.url = BASE;
w.refreshAfterDate = p.next;

if (fam.startsWith("accessory")) {
  // Kilit ekranı 1x1: sadece göz bağlı taş
  const img = w.addImage(await getImage(p.icon));
  img.centerAlignImage();
} else {
  w.backgroundImage = await getImage(p.card);
  w.setPadding(10, 12, 12, 12);
  w.addSpacer();
  const t = w.addText(p.msg);
  t.font = Font.boldSystemFont(fam === "small" ? 14 : 17);
  t.textColor = new Color("#F4EFE7");
  t.minimumScaleFactor = 0.7;
  t.lineLimit = 2;
}
if (config.runsInWidget) Script.setWidget(w); else await w.presentSmall();
Script.complete();
