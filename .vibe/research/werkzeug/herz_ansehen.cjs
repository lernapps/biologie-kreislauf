// (aus lunge_ansehen.cjs) Rendert src/models/herz.glb mit three.js (GLTFLoader) wie der Betrachter der App (Kamera 40 Grad, Neigung 0,2,
// Abstand = Einpassen mal 1,05, gleiches Licht) in vier Drehungen und als Poster (erste Ansicht, von vorn).
// Aufruf im Repo-Ordner:  node .vibe/research/werkzeug/herz_ansehen.cjs [modell.glb] [name]
// Ergebnis: .vibe/research/preview/<name>-{vorn,links,hinten,rechts}.png, <name>-marker.png,
//           src/images/modell-<name>.png, Marker-Koordinaten in Prozent auf der Konsole.
const http = require("http");
const fs = require("fs");
const path = require("path");
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || "playwright"); // global: PLAYWRIGHT_MODULE=/opt/node22/lib/node_modules/playwright;

const root = process.cwd();
const model = process.argv[2] || "src/models/herz.glb";
const name = process.argv[3] || "herz";
const W = 1200;
const H = 900;
// Marker: Knoten und gewünschte Stelle (Anteil der Knoten-Box: x von Körper-rechts nach links, y von unten nach oben)
const MARKER = [
  ["Rechter_Vorhof", 0.3, 0.6],
  ["Rechte_Kammer", 0.5, 0.3],
  ["Linker_Vorhof", 0.8, 0.75],
  ["Linke_Kammer", 0.75, 0.35],
  ["Aorta", 0.4, 0.85],
  ["Lungenarterie", 0.62, 0.62],
  ["Lungenvenen", 0.9, 0.5],
  ["Obere_Hohlvene", 0.5, 0.6],
  ["Untere_Hohlvene", 0.5, 0.3],
  ["Segelklappe_rechts", 0.5, 0.5],
  ["Segelklappe_links", 0.5, 0.5],
  ["Taschenklappe_Lungenarterie", 0.5, 0.5],
  ["Taschenklappe_Aorta", 0.5, 0.5],
];
const MUSKEL = ["Herzmuskel"];
const RAEUME = ["Herzmuskel", "Rechter_Vorhof", "Rechte_Kammer", "Linker_Vorhof", "Linke_Kammer"];

const page_html = `<!doctype html><meta charset="utf-8"><style>html,body{margin:0;background:transparent}</style>
<script type="importmap">{"imports":{"three":"/node_modules/three/build/three.module.js","three/addons/":"/node_modules/three/examples/jsm/"}}</script>
<script type="module">
import * as THREE from "three";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
const W=${W},H=${H},ratio=W/H;
const gltf = await new GLTFLoader().loadAsync("/${model}");
const scene = new THREE.Scene();
scene.add(gltf.scene);
scene.add(new THREE.HemisphereLight(0xffffff, 0x8899aa, 1.2));
const sun = new THREE.DirectionalLight(0xffffff, 1.6);
sun.position.set(3, 4, 5);
scene.add(sun);
scene.updateMatrixWorld(true);
const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1);
renderer.setSize(W, H, false);
document.body.append(renderer.domElement);
const box = new THREE.Box3().setFromObject(gltf.scene);
const bounds = box.getBoundingSphere(new THREE.Sphere());
const size = box.getSize(new THREE.Vector3());
const camera = new THREE.PerspectiveCamera(40, ratio, bounds.radius / 100, bounds.radius * 20);
const slope = Math.tan(((camera.fov / 2) * Math.PI) / 180);
const fit = Math.max(size.y / 2 / slope, size.x / 2 / (slope * ratio)) + size.z / 2;
const distance = fit * 1.05;
window.show = (yaw, pitch = 0.2, hide = []) => {
  gltf.scene.traverse((o) => { if (o.name) o.visible = !hide.includes(o.name); });
  camera.position.set(
    bounds.center.x + Math.sin(yaw) * Math.cos(pitch) * distance,
    bounds.center.y + Math.sin(pitch) * distance,
    bounds.center.z + Math.cos(yaw) * Math.cos(pitch) * distance);
  camera.lookAt(bounds.center);
  camera.updateMatrixWorld();
  renderer.render(scene, camera);
  return renderer.domElement.toDataURL("image/png");
};
const seeThrough = (m) => m.material.transparent && m.material.opacity < 0.9;
// Marker: sichtbarer Punkt des Teils, der der gewünschten Stelle am nächsten liegt (erste Ansicht)
window.markers = (wanted) => {
  window.show(0);
  const meshes = [];
  gltf.scene.traverse((o) => { if (o.isMesh) meshes.push(o); });
  const solid = meshes.filter((m) => !seeThrough(m));
  const ray = new THREE.Raycaster();
  return wanted.map(([node, fx, fy]) => {
    const part = gltf.scene.getObjectByName(node);
    if (!part) return { node, missing: true };
    const at = gltf.scene.getObjectByName("Punkt_" + node);
    if (at) { // leerer Knoten: der Marker sitzt fest auf diesem Punkt (at:)
      const s = at.getWorldPosition(new THREE.Vector3()).project(camera);
      return { node, at: at.name, x: +((s.x + 1) / 2 * 100).toFixed(1), y: +((1 - s.y) / 2 * 100).toFixed(1) };
    }
    const b = new THREE.Box3().setFromObject(part);
    const goal = new THREE.Vector3(b.min.x + fx * (b.max.x - b.min.x), b.min.y + fy * (b.max.y - b.min.y), (b.min.z + b.max.z) / 2).project(camera);
    const pos = part.geometry.getAttribute("position");
    let best = null, seen = 0;
    for (let i = 0; i < pos.count; i++) {
      const p = new THREE.Vector3().fromBufferAttribute(pos, i).applyMatrix4(part.matrixWorld);
      const s = p.clone().project(camera);
      const d = Math.hypot((s.x - goal.x) * ratio, s.y - goal.y);
      if (best && d >= best.d) continue;
      const way = p.clone().sub(camera.position); const len = way.length();
      ray.set(camera.position, way.normalize());
      const hit = ray.intersectObjects(seeThrough(part) ? [...solid, part] : solid, false)[0];
      const visible = !hit || hit.object === part || hit.distance >= len * 0.98;
      if (!visible) continue;
      seen++;
      best = { d, x: (s.x + 1) / 2 * 100, y: (1 - s.y) / 2 * 100 };
    }
    if (!best) {
      const m = b.getCenter(new THREE.Vector3()).project(camera);
      return { node, x: +((m.x + 1) / 2 * 100).toFixed(1), y: +((1 - m.y) / 2 * 100).toFixed(1), verdeckt: true };
    }
    return { node, x: +best.x.toFixed(1), y: +best.y.toFixed(1), sichtbarePunkte: seen };
  });
};
window.info = () => {
  let tris = 0; const parts = [];
  gltf.scene.traverse((o) => { if (o.isMesh) { const t = o.geometry.index.count / 3; tris += t; parts.push([o.name, t, o.material.name, "#" + o.material.color.getHexString(THREE.SRGBColorSpace), o.material.transparent, o.material.opacity, !!o.geometry.getAttribute("normal")]); } });
  return { tris, parts, size: size.toArray(), center: bounds.center.toArray() };
};
window.ready = true;
</script>`;

const types = {
  ".js": "text/javascript",
  ".mjs": "text/javascript",
  ".glb": "model/gltf-binary",
  ".html": "text/html",
};
const server = http.createServer((req, res) => {
  const url = decodeURIComponent(req.url.split("?")[0]);
  if (url === "/") return res.writeHead(200, { "content-type": "text/html" }).end(page_html);
  const file = path.join(root, path.normalize(url));
  if (!file.startsWith(root) || !fs.existsSync(file)) return res.writeHead(404).end();
  res.writeHead(200, { "content-type": types[path.extname(file)] || "application/octet-stream" });
  fs.createReadStream(file).pipe(res);
});

(async () => {
  await new Promise((r) => server.listen(0, "127.0.0.1", r));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: W, height: H } });
  const errors = [];
  page.on("console", (m) => m.type() === "error" && errors.push(m.text()));
  page.on("pageerror", (e) => errors.push(String(e)));
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  await page.waitForFunction("window.ready === true", null, { timeout: 60000 }).catch(() => {});
  if (errors.length) console.log("Fehler:", errors);
  const save = async (file, yaw, hide, background) => {
    const data = await page.evaluate(([y, h]) => window.show(y, 0.2, h), [yaw, hide || []]);
    let buffer = Buffer.from(data.split(",")[1], "base64");
    if (background) {
      // auf hellem Grund, damit man die Vorschau gut ansehen kann
      const p2 = await browser.newPage({ viewport: { width: W, height: H } });
      await p2.setContent(`<body style="margin:0;background:${background}"><img src="${data}">`);
      buffer = await p2.screenshot();
      await p2.close();
    }
    fs.mkdirSync(path.dirname(file), { recursive: true });
    fs.writeFileSync(file, buffer);
    console.log(file, buffer.length, "Bytes");
  };
  const out = ".vibe/research/preview";
  await save(`${out}/${name}-vorn.png`, 0, [], "#f4f6fa");
  await save(`${out}/${name}-links.png`, Math.PI / 2, [], "#f4f6fa");
  await save(`${out}/${name}-hinten.png`, Math.PI, [], "#f4f6fa");
  await save(`${out}/${name}-rechts.png`, -Math.PI / 2, [], "#f4f6fa");
  for (const [wo, yaw] of [
    ["vorn", 0],
    ["links", Math.PI / 2],
    ["hinten", Math.PI],
    ["rechts", -Math.PI / 2],
  ]) {
    await save(`${out}/${name}-${wo}-ohne-muskel.png`, yaw, MUSKEL, "#f4f6fa");
    await save(`${out}/${name}-${wo}-nur-klappen-gefaesse.png`, yaw, RAEUME, "#f4f6fa");
  }
  await save(`src/images/modell-${name}.png`, 0, []);
  console.log(JSON.stringify(await page.evaluate("window.info()")));
  const marks = await page.evaluate((m) => window.markers(m), MARKER);
  console.log(JSON.stringify(marks));
  // Marker auf dem Poster zur Kontrolle
  const poster = fs.readFileSync(`src/images/modell-${name}.png`).toString("base64");
  const p3 = await browser.newPage({ viewport: { width: W, height: H } });
  await p3.setContent(
    `<body style="margin:0;background:#f4f6fa"><div style="position:relative;width:${W}px;height:${H}px"><img src="data:image/png;base64,${poster}">${marks
      .filter((m) => m.x != null)
      .map(
        (m, i) =>
          `<span style="position:absolute;left:${m.x}%;top:${m.y}%;transform:translate(-50%,-50%);width:28px;height:28px;border-radius:50%;background:#123;color:#fff;font:bold 16px/28px sans-serif;text-align:center">${i + 1}</span>`,
      )
      .join("")}</div>`,
  );
  fs.writeFileSync(`${out}/${name}-marker.png`, await p3.screenshot());
  await browser.close();
  server.close();
})();
