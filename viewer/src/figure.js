// Draws one exercise: the muscle figure, its equipment and the coloured muscles.
import * as THREE from "three";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";
import { OrbitControls } from "three/examples/jsm/controls/OrbitControls.js";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { MeshoptDecoder } from "three/examples/jsm/libs/meshopt_decoder.module.js";

export const ROLE = { drives: [232, 92, 10], assists: [246, 182, 84], holds: [240, 228, 60], stretched: [52, 124, 214] };
const FINISH = { textile: [0x7a5c8e, .95, 0], wood: [0xb98a55, .7, 0], rubber: [0x24272c, .85, 0], steel: [0xaeb4bb, .35, .7], iron: [0x34383e, .5, .4], mat: [0x33566b, .95, 0], band: [0x1f9d63, .6, 0] };
export const mat = (n) => { const [color, roughness, metalness] = FINISH[n]; return new THREE.MeshStandardMaterial({ color, roughness, metalness }); };

export function dumbbell(size) {           // lies along +Z, the middle of the handle at the origin; with `sleeve` it is a barbell: the plates sit that far in from the ends
  const g = new THREE.Group(), add = (r, l, z, m, seg = 32) => {
    const o = new THREE.Mesh(new THREE.CylinderGeometry(r, r, l, seg), mat(m)); o.rotation.x = Math.PI / 2; o.position.z = z; o.castShadow = true; g.add(o); };
  add(size.handle, size.length - 0.01, 0, "steel");
  const sleeve = size.sleeve ?? 0;
  for (const s of [-1, 1]) {
    add(size.head, size.plate, s * ((size.length - size.plate) / 2 - sleeve), "iron", sleeve ? 72 : 36);
    if (sleeve) { add(.025, sleeve + size.plate, s * (size.length - sleeve - size.plate) / 2, "steel"); add(.04, .03, s * (size.length / 2 - sleeve - size.plate - .015), "steel"); }
  }
  return g;
}

export function kettlebell(size) {         // the grip lies along +Z with its middle at the origin, the ball below it along -Y
  const g = new THREE.Group(), add = (geometry, m) => { const o = new THREE.Mesh(geometry, mat(m)); o.castShadow = true; g.add(o); return o; };
  const w = size.width / 2 - size.handle, d = size.drop, low = Math.acos(-size.base / size.ball);   // the ball is cut off flat at the base
  const line = [[-.70, -.82], [-.36, -1], [-.12, -.94], [0, -.65], [0, 0], [0, .65], [-.12, .94], [-.36, 1], [-.70, .82]].map(([y, z]) => new THREE.Vector3(0, y * d, z * w));
  add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(line), 64, size.handle, 16), "steel");
  add(new THREE.SphereGeometry(size.ball, 48, 32, 0, 2 * Math.PI, 0, low), "iron").position.y = -d;
  const foot = add(new THREE.CircleGeometry(size.ball * Math.sin(low), 48), "iron"); foot.rotation.x = Math.PI / 2; foot.position.y = -d - size.base;
  return g;
}

export class Band {                        // straight pieces through the points of a path: a round tube, or with `width` a flat strip that stands across the plane of its loop
  constructor({ size, path, closed, finish }) {
    const flat = size.width, m = mat(finish ?? "band"), piece = flat ? new THREE.BoxGeometry(size.thick, size.width, 1) : new THREE.CylinderGeometry(size.radius, size.radius, 1, 16).rotateX(Math.PI / 2);
    const bend = flat ? new THREE.CylinderGeometry(size.thick / 2, size.thick / 2, size.width, 12) : new THREE.SphereGeometry(size.radius, 16, 12), part = (g) => { const o = new THREE.Mesh(g, m); o.castShadow = true; this.group.add(o); return o; };
    this.group = new THREE.Group(); this.path = path; this.flat = flat; this.at = path.map(() => new THREE.Vector3()); this.bends = path.map(() => part(bend)); this.pieces = path.slice(closed ? 0 : 1).map(() => part(piece));
  }
  seek(i, j, u) {                          // between the frames i and j
    const P = this.at, n = P.length, y = new THREE.Vector3(), x = new THREE.Vector3(), z = new THREE.Vector3(), B = new THREE.Vector3(), turn = new THREE.Matrix4();
    this.path.forEach((p, k) => P[k].fromArray(p[i] ?? p[0]).lerp(B.fromArray(p[j] ?? p[0]), u));   // one entry: the point does not move
    if (this.flat) { P.forEach((p, k) => y.add(x.crossVectors(p, P[(k + 1) % n]))); y.normalize(); }
    this.pieces.forEach((o, k) => {
      const a = P[k], b = P[(k + 1) % n]; z.subVectors(b, a); o.position.lerpVectors(a, b, .5); o.scale.z = Math.max(z.length(), 1e-6);
      if (this.flat) { x.crossVectors(y, z).normalize(); o.quaternion.setFromRotationMatrix(turn.makeBasis(x, y, z.crossVectors(x, y))); } else o.quaternion.setFromUnitVectors(B.set(0, 0, 1), z.normalize());
    });
    this.bends.forEach((o, k) => { o.position.copy(P[k]); if (this.flat) o.quaternion.setFromUnitVectors(B.set(0, 1, 0), y); });
  }
}

export class Figure {
  constructor(canvas, meta) {
    this.meta = meta; this.cells = new Map(meta.structures.map((s) => [s.id, s]));
    this.r = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
    this.r.setPixelRatio(Math.min(devicePixelRatio, 2)); this.r.shadowMap.enabled = true; this.r.shadowMap.type = THREE.PCFSoftShadowMap;
    this.scene = new THREE.Scene(); this.cam = new THREE.PerspectiveCamera(32, 1, .1, 30);
    this.ctl = new OrbitControls(this.cam, canvas); this.ctl.enablePan = false; this.ctl.minDistance = 1.6; this.ctl.maxDistance = 7; this.ctl.maxPolarAngle = 1.68;
    this.scene.add(new THREE.HemisphereLight(0xffffff, 0x8a8f98, 2.0));
    const sun = new THREE.DirectionalLight(0xffffff, 2.4); sun.position.set(2.2, 4, 2.6); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
    Object.assign(sun.shadow.camera, { left: -2, right: 2, top: 2.2, bottom: -1.5, near: .5, far: 9 }); sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.01; this.scene.add(sun);
    const back = new THREE.DirectionalLight(0xdfe8ff, 1.0); back.position.set(-2, 2, -3); this.scene.add(back);
    const floor = new THREE.Mesh(new THREE.CircleGeometry(2.6, 64), new THREE.ShadowMaterial({ opacity: .28 })); floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; this.scene.add(floor);
    this.props = new THREE.Group(); this.scene.add(this.props);
  }
  async load(buffer) {
    const { scene } = await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).parseAsync(buffer, "");
    const p = this.meta.palette; this.data = new Uint8Array(p.width * p.height * 4);
    this.tex = new THREE.DataTexture(this.data, p.width, p.height, THREE.RGBAFormat); this.tex.colorSpace = THREE.SRGBColorSpace;
    this.tex.flipY = false; this.tex.minFilter = this.tex.magFilter = THREE.LinearFilter; this.tex.generateMipmaps = false;
    this.bones = {};
    scene.traverse((o) => { if (o.isBone) this.bones[o.name] = o; if (o.isSkinnedMesh) { o.frustumCulled = false; o.castShadow = o.receiveShadow = true; o.material.map = this.tex; } });
    this.root = this.bones.root ?? scene.getObjectByName("root"); this.bones.root = this.root;
    this.scene.add(scene); this.roles({});
  }
  paint(cell, c) {
    const { rows, cellPixels, width, shadeMin } = this.meta.palette;
    for (let r = 0; r < rows; r++) { const f = shadeMin + (1 - shadeMin) * r / (rows - 1);
      for (let p = 0; p < cellPixels; p++) this.data.set([c[0] * f, c[1] * f, c[2] * f, 255], (r * width + cell * cellPixels + p) * 4); }
  }
  roles(use) {                              // {drives: [ids], ...}; an id without _r/_l means both sides
    const base = new Map(this.meta.layers), soft = [168, 160, 158];
    const own = (s) => s.defaultColor ?? (s.layer === "muscles" || s.layer === "shell" ? soft : base.get(s.layer));
    const lit = new Map();
    for (const role of ["stretched", "holds", "assists", "drives"]) for (const id of use[role] ?? [])
      for (const n of [id, id + "_r", id + "_l"]) { const s = this.cells.get(n); if (s) { lit.set(n, ROLE[role]); for (const f of s.surface ?? []) lit.set(f, ROLE[role]); } }
    for (const s of this.meta.structures) this.paint(s.cell, lit.get(s.id) ?? own(s));
    for (const p of this.meta.patches) this.paint(p.cell, p.deep.map((d) => lit.get(d)).find(Boolean) ?? lit.get(p.covering) ?? own(this.cells.get(p.covering)));
    this.tex.needsUpdate = true;
  }
  open(ex) {
    this.ex = ex; this.props.clear(); this.bells = []; this.bands = (ex.bands ?? []).map((b) => new Band(b)); for (const b of this.bands) this.props.add(b.group);
    for (const p of ex.props ?? []) {
      const s = p.size, o = new THREE.Mesh(new RoundedBoxGeometry(s[0], s[1], s[2], 4, Math.min(p.edge ?? .005, Math.min(...s) / 2.01)), mat(p.finish)); o.position.set(...p.at); o.rotation.x = -(p.tilt ?? 0) * Math.PI / 180; o.castShadow = o.receiveShadow = true; this.props.add(o); }
    for (const b of ex.dumbbells ?? []) { const o = b.size.ball ? kettlebell(b.size) : dumbbell(b.size); this.props.add(o); this.bells.push([o, b]); }
    for (const [n, b] of Object.entries(this.bones)) if (n !== "root") b.quaternion.identity();
    this.root.quaternion.identity();
    this.roles(ex.use); this.view(ex.view);
  }
  view([az, el, dist, x, y, z]) {
    const a = az * Math.PI / 180, e = el * Math.PI / 180; this.ctl.target.set(x, y, z);
    this.fit = [a, e, dist]; this.frame();
  }
  frame() { if (!this.fit) return; const [a, e, d0] = this.fit, k = Math.max(1, 1.25 / this.cam.aspect), d = d0 * k, t = this.ctl.target;
    this.cam.position.set(t.x + d * Math.cos(e) * Math.sin(a), t.y + d * Math.sin(e), t.z + d * Math.cos(e) * Math.cos(a)); this.ctl.update(); }
  seek(t) {
    const c = this.ex, x = Math.min(Math.max(t, 0), c.duration) * c.fps, i = Math.min(Math.floor(x), c.frames - 1), j = Math.min(i + 1, c.frames - 1), u = x - i;
    const A = new THREE.Quaternion(), B = new THREE.Quaternion();
    for (const [n, q] of Object.entries(c.rotations)) { const b = this.bones[n]; if (!b) continue; if (q.length === 1) b.quaternion.fromArray(q[0]); else b.quaternion.copy(A.fromArray(q[i]).slerp(B.fromArray(q[j]), u)); } // one entry: the joint does not move
    const p = c.rootTranslation; this.root.position.set(...p[i].map((v, k) => v + (p[j][k] - v) * u));
    for (const [o, b] of this.bells) { o.position.set(...b.at[i].map((v, k) => v + (b.at[j][k] - v) * u)); o.quaternion.copy(A.fromArray(b.turn[i]).slerp(B.fromArray(b.turn[j]), u)); }
    for (const b of this.bands) b.seek(i, j, u);
  }
  size(w, h) { this.r.setSize(w, h, false); this.cam.aspect = w / h; this.cam.updateProjectionMatrix(); this.frame(); }
  draw() { this.ctl.update(); this.r.render(this.scene, this.cam); }
}
