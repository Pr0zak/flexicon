// New Year glasses for every figure on the page, up to and including 7 January 2027. After that this file does nothing
// and can be removed together with its lines in main.js (glasses, inSeason, mix). The embed does not use it.
import * as THREE from "three";

const UNTIL = new Date(2027, 0, 8);
export const inSeason = (query, now = new Date()) => (query.has("glasses") ? query.get("glasses") !== "0" : now < UNTIL);

// None of them is a muscle colour (orange, amber, yellow, blue)
const COLOURS = [0xf0359f, 0x14c4ae, 0x8b3fe0, 0x35b54a, 0xc01f4a];

// The strokes of a digit in a box 1 wide and 1.5 high, its middle at the origin
const V = (x, y) => new THREE.Vector3(x, y, 0), line = (...p) => { const c = new THREE.CurvePath(); for (let i = 1; i < p.length; i++) c.add(new THREE.LineCurve3(p[i - 1], p[i])); return c; };
const smooth = (points, closed = false) => new THREE.CatmullRomCurve3(points, closed);
const DIGIT = {
  0: () => [smooth(Array.from({ length: 12 }, (_, i) => V(.48 * Math.cos(i * Math.PI / 6), .74 * Math.sin(i * Math.PI / 6))), true)],
  2: () => [smooth([V(-.46, .38), V(-.3, .68), V(.05, .75), V(.4, .56), V(.4, .22), V(.05, -.2), V(-.46, -.72)]), line(V(-.48, -.73), V(.5, -.73))],
  7: () => [line(V(-.48, .73), V(.48, .73)), line(V(.48, .73), V(-.12, -.75))],
};

export function glasses(head) {             // hung on the head joint, so they follow every movement; metres
  const g = new THREE.Group(), size = .046, step = .056, thick = .0066, paint = Array.from({ length: 4 }, () => new THREE.MeshStandardMaterial({ roughness: .35, metalness: .1 }));
  const add = (geometry, material, x = 0, y = 0, z = 0) => { const m = new THREE.Mesh(geometry, material); m.position.set(x, y, z); m.castShadow = true; g.add(m); return m; };
  [..."2027"].forEach((n, i) => { const x = (i - 1.5) * step, m = paint[i];
    for (const c of DIGIT[n]()) { const tube = new THREE.TubeGeometry(c, 48, thick / size, 10, !!c.closed); tube.scale(size, size, size); add(tube, m, x); 
      if (!c.closed) for (const t of [0, 1]) { const e = c.getPoint(t); add(new THREE.SphereGeometry(thick, 12, 8), m, x + e.x * size, e.y * size); } } });
  for (const s of [-1, 1]) { const arm = add(new THREE.CylinderGeometry(.004, .004, .135, 10), s < 0 ? paint[0] : paint[3], s * .106, .012, -.066); arm.rotation.x = Math.PI / 2; }
  add(new THREE.CylinderGeometry(.0045, .0045, step * 3.8, 10), paint[1], 0, .034, -.004).rotation.z = Math.PI / 2;   // the bar that holds the digits together
  g.position.set(0, .046, .131); head.add(g);
  return (id) => {                           // four different colours, a mix of its own for every exercise
    const left = [...COLOURS]; let n = [...id].reduce((h, c) => (h * 31 + c.charCodeAt(0)) >>> 0, 7);
    for (const m of paint) { const c = left.splice(n % left.length, 1)[0]; n = Math.imul(n ^ (n >>> 13), 2654435761) >>> 0; m.color.set(c); m.emissive.set(c).multiplyScalar(.22); } };
}
