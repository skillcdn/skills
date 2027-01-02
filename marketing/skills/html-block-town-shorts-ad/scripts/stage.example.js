// The stage of a block-town film: the renderer, block people with drawn faces, a street, the light and the camera.
// Copy it beside scenes.js and render.mjs as stage.js. It runs in the page render.mjs opens; three.js comes from
// node_modules. One unit is about half a person; people stand on y 0 and look toward +z, where the camera is.
// A frame is a pure function of its time: no clock, no Math.random, so frames render in any order and on several
// pages at once, and one shot can be rendered again alone.
import * as THREE from "three";
import { RoundedBoxGeometry } from "three/addons/geometries/RoundedBoxGeometry.js";
import { EffectComposer } from "three/addons/postprocessing/EffectComposer.js";
import { RenderPass } from "three/addons/postprocessing/RenderPass.js";
import { UnrealBloomPass } from "three/addons/postprocessing/UnrealBloomPass.js";
import { OutputPass } from "three/addons/postprocessing/OutputPass.js";

export { THREE };
export const W = 1080;
export const H = 1450; // the picture under the title band: 1920 less the 470 of BAND in cut.py
const LIFT = 330; // what the camera looks at stands this much above the middle, clear of captions and the app's buttons

// Numbers for motion: every one takes the time and gives a pose.
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const mix = (a, b, k) => a + (b - a) * k;
export const ease = (t, a, b) => { const x = clamp((t - a) / (b - a)); return x * x * (3 - 2 * x); };
export const snap = (t, a, b) => 1 - (1 - clamp((t - a) / (b - a))) ** 3; // fast, then settles: a grab, a drop, a turn
let seed = 7;
export function random(a = 0, b = 1) { // the same numbers on every page, so every page builds the same town
  seed = (seed * 1664525 + 1013904223) >>> 0;
  return a + ((b - a) * seed) / 4294967296;
}

const renderer = new THREE.WebGLRenderer({ preserveDrawingBuffer: true, powerPreference: "high-performance" });
renderer.setSize(W, H);
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
document.body.append(renderer.domElement);
export const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(40, W / H, 0.05, 200);
const composer = new EffectComposer(renderer, new THREE.WebGLRenderTarget(W, H, { samples: 4, type: THREE.HalfFloatType }));
composer.addPass(new RenderPass(scene, camera));
composer.addPass(new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), 0.2, 0.45, 0.95));
composer.addPass(new OutputPass());

export const material = (color, more = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.82, ...more });
export function box(parent, [w, h, d], mat, [x, y, z] = [0, 0, 0], round = 0.05) {
  const shape = round
    ? new RoundedBoxGeometry(w, h, d, 3, Math.min(round, w / 2.1, h / 2.1, d / 2.1))
    : new THREE.BoxGeometry(w, h, d);
  const mesh = new THREE.Mesh(shape, mat);
  mesh.position.set(x, y, z);
  mesh.castShadow = mesh.receiveShadow = true;
  parent?.add(mesh);
  return mesh;
}
export async function photo(path) { // a texture from a file of the film's folder: the product's logo, a screenshot
  const texture = await new THREE.TextureLoader().loadAsync(path);
  texture.colorSpace = THREE.SRGBColorSpace;
  texture.anisotropy = 8;
  return texture;
}
export function picture(w, h, draw) { // a texture drawn with canvas calls: a shirt, a label, a clock; its words in "64px Film"
  const canvas = Object.assign(document.createElement("canvas"), { width: w, height: h });
  draw(canvas.getContext("2d"), w, h);
  const texture = new THREE.CanvasTexture(canvas);
  texture.colorSpace = THREE.SRGBColorSpace;
  texture.anisotropy = 8;
  return texture;
}

// Faces. A look is eyes, brows (up at the middle above 0, down below 0) and a mouth; add looks here.
const LOOKS = {
  calm: ["dot", 0, "flat"], worry: ["dot", 0.8, "frown"], scared: ["wide", 1, "zigzag"], stern: ["wide", -1, "frown"],
  soft: ["arc", 0.2, "smile"], grin: ["arc", 0.9, "teeth"], sleepy: ["half", 0.3, "flat"], yawn: ["shut", 0.9, "yawn"],
  left: ["left", 0.9, "zigzag"], right: ["right", 0.9, "zigzag"], // a glance, by the side of the picture
};
const INK = "#151015";
const faces = {};
function face(look, open, blink = false) {
  const [awake, brow, mouth] = LOOKS[look];
  const eyes = blink && (awake === "dot" || awake === "half") ? "shut" : awake; // a stare does not blink
  const say = open ? "open" : mouth;
  return (faces[`${eyes}${brow}${say}`] ||= picture(640, 600, (g) => {
    g.scale(2, 2);
    g.lineCap = g.lineJoin = "round";
    const dot = (x, y, rx, ry, color) => { g.fillStyle = color; g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, 7); g.fill(); };
    const line = (width, ...p) => {
      g.strokeStyle = INK; g.lineWidth = width; g.beginPath(); g.moveTo(p[0], p[1]);
      for (let i = 2; i < p.length; i += 4) g.quadraticCurveTo(p[i], p[i + 1], p[i + 2], p[i + 3]);
      g.stroke();
    };
    for (const side of [-1, 1]) {
      const x = 160 + side * 66;
      if (eyes === "dot") { dot(x, 145, 19, 27, INK); dot(x - 6, 134, 7, 8, "#fff"); }
      if (eyes === "wide") { dot(x, 140, 40, 46, INK); dot(x, 140, 33, 39, "#fff"); dot(x, 143, 11, 13, INK); }
      if (eyes === "left" || eyes === "right") { dot(x, 140, 42, 46, INK); dot(x, 140, 35, 39, "#fff"); dot(x + (eyes === "left" ? -19 : 19), 145, 14, 17, INK); }
      if (eyes === "half") { dot(x, 150, 22, 20, INK); g.clearRect(x - 30, 120, 60, 28); line(9, x - 28, 148, x, 146, x + 28, 148); }
      if (eyes === "arc") line(12, x - 30, 150, x, 114, x + 30, 150);
      if (eyes === "shut") line(12, x - 30, 138, x, 168, x + 30, 138);
      line(11, x + side * 30, 86 + brow * 10, x, 78, x - side * 30, 86 - brow * 14);
      dot(160 + side * 112, 192, 26, 15, "rgba(255,110,110,.28)");
    }
    if (say === "flat") line(11, 134, 224, 160, 229, 186, 224);
    if (say === "smile") line(12, 120, 212, 160, 250, 200, 212);
    if (say === "frown") line(12, 126, 234, 160, 206, 194, 234);
    if (say === "zigzag") line(10, 112, 230, 124, 212, 136, 226, 148, 240, 160, 226, 172, 212, 184, 226, 196, 240, 208, 226);
    if (say === "open") { dot(160, 224, 24, 20, "#3a0d12"); dot(160, 234, 14, 8, "#e8606a"); }
    if (say === "yawn") { dot(160, 226, 42, 46, "#3a0d12"); dot(160, 250, 26, 18, "#e8606a"); }
    if (say === "teeth") {
      g.beginPath(); g.roundRect(92, 192, 136, 58, 24); g.fillStyle = "#fff"; g.fill();
      g.strokeStyle = INK; g.lineWidth = 9; g.stroke(); g.lineWidth = 5;
      for (const x of [126, 160, 194]) line(5, x, 196, x, 221, x, 246);
    }
  }));
}

// A block person. Scale one by 3 to 4.5 for a giant; turn head, arms and legs by their rotation. An arm's rotation.x
// below 0 brings it forward: -1.2 holds a thing before the chest, -2.3 lifts the hand beside the cheek. rotation.z
// opens it outward, below 0 for armL (the picture's left) and above 0 for armR; the other sign lays it over the face.
const people = [];
export function person({ skin = 0xf2c9a1, top = 0x3e7d78, pants = 0x2e3548, shoe = 0x1c1c22, hair = 0x2a1c16, style = "mop" } = {}) {
  const who = new THREE.Group();
  const [skinned, topped, trousers, shoes, hairy] = [skin, top, pants, shoe, hair].map((c) =>
    c.isTexture ? material(0xffffff, { map: c }) : material(c));
  who.body = box(who, [0.88, 0.88, 0.48], topped, [0, 1.24, 0], 0.14);
  const limb = (x, y, w, cloth, end, tip) => {
    const joint = new THREE.Group();
    joint.position.set(x, y, 0);
    box(joint, [w, 0.86, 0.44], cloth, [0, -0.37, 0], 0.14);
    box(joint, [w * 1.03, tip, 0.46], end, [0, -0.72, end === shoes ? 0.03 : 0], 0.09);
    who.add(joint);
    return joint;
  };
  who.legL = limb(-0.22, 0.82, 0.41, trousers, shoes, 0.2);
  who.legR = limb(0.22, 0.82, 0.41, trousers, shoes, 0.2);
  who.armL = limb(-0.65, 1.62, 0.38, topped, skinned, 0.24);
  who.armR = limb(0.65, 1.62, 0.38, topped, skinned, 0.24);
  who.head = new THREE.Group();
  who.head.position.y = 1.69;
  who.add(who.head);
  box(who.head, [0.82, 0.76, 0.78], skinned, [0, 0.4, 0], 0.2);
  const mask = new THREE.MeshStandardMaterial({ transparent: true, roughness: 0.9, map: face("calm", false) });
  const plane = new THREE.Mesh(new THREE.PlaneGeometry(0.78, 0.73), mask);
  plane.position.set(0, 0.39, 0.396);
  who.head.add(plane);
  const tuft = (size, at, tilt = 0) => { box(who.head, size, hairy, at, 0.07).rotation.z = tilt; };
  if (style === "bald") for (const s of [-1, 1]) tuft([0.14, 0.3, 0.6], [s * 0.43, 0.42, -0.12]);
  else {
    tuft([0.94, 0.3, 0.9], [0, 0.8, -0.02]);
    tuft([0.9, style === "bob" ? 0.66 : 0.5, 0.24], [0, style === "bob" ? 0.4 : 0.5, -0.38]);
    if (style === "bob") for (const s of [-1, 1]) tuft([0.16, 0.66, 0.6], [s * 0.44, 0.42, -0.12]);
    for (let i = 0; i < 5; i++) tuft([0.24, 0.2, 0.16], [-0.34 + i * 0.17, 0.73 + (i % 2) * 0.03, 0.38], (i - 2) * 0.14);
    if (style === "mop") for (let i = 0; i < 7; i++) tuft([0.26, 0.26, 0.26], [random(-0.34, 0.34), 0.93, random(-0.3, 0.25)], random(-0.6, 0.6));
  }
  let now = ["calm", false];
  who.look = (look, open = false) => { now = [look, open]; mask.map = face(look, open); };
  who.live = (t) => { // on top of any pose, so that nobody stands like a picture: a breath, and a blink every three seconds
    const breath = 0.018 * Math.sin(t * 2.6);
    who.body.scale.y += breath;
    who.head.position.y += breath;
    if ((t + 1) % 2.9 < 0.1) mask.map = face(...now, true);
  };
  people.push(who);
  return actor(who);
}

// What moves or comes and goes is an actor: before every frame it is hidden and every part of it is put back as it
// was built, so a scene states only what it needs and nothing of the shot before is left in it.
const actors = [];
export function actor(object) {
  const parts = [];
  object.traverse((o) => parts.push([o, o.position.clone(), o.rotation.clone(), o.scale.clone()]));
  actors.push([object, parts]);
  scene.add(object);
  return object;
}
function reset() {
  for (const [object, parts] of actors) {
    object.visible = false;
    object.look?.("calm");
    for (const [o, position, rotation, scale] of parts) { o.position.copy(position); o.rotation.copy(rotation); o.scale.copy(scale); }
  }
  key.intensity = 0;
}

// A street with a row of houses on each side, running away from the camera along -z. Give each film its own colours.
const windows = [];
export function town({ ground = 0x86a86b, roof = 0x4a2f33, walls = [0xc6503f, 0x3e7d78, 0xd9a441, 0x5b6fa8, 0xb56a8b], leaf = 0x3c6b46 } = {}) {
  const street = new THREE.Group();
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(90, 90), material(ground, { roughness: 0.95 }));
  floor.rotation.x = -Math.PI / 2;
  floor.receiveShadow = true;
  street.add(floor);
  box(street, [4.6, 0.04, 60], material(0xcdbf9f), [0, 0.01, -18], 0);
  const frame = material(0xf3ead8);
  const gable = new THREE.ExtrudeGeometry(new THREE.Shape([[-2, 0], [2, 0], [0, 1.75]].map((p) => new THREE.Vector2(...p))), { depth: 3.6, bevelEnabled: false });
  const house = (x, z, turn, color, size) => {
    const home = new THREE.Group();
    home.position.set(x, 0, z);
    home.rotation.y = turn;
    home.scale.setScalar(size);
    const wall = material(color);
    box(home, [4, 2.7, 3.6], wall, [0, 1.35, 0], 0.02);
    const top = new THREE.Mesh(gable, wall);
    top.position.set(0, 2.7, -1.8);
    home.add(top);
    for (const s of [-1, 1]) box(home, [2.95, 0.22, 4.2], material(roof), [s * 1.1, 3.64, 0], 0.03).rotation.z = -s * 0.72;
    box(home, [0.55, 1.3, 0.55], material(0x8a4b40), [1.1, 4.2, -0.7], 0.03);
    box(home, [0.98, 1.75, 0.12], frame, [0.95, 0.9, 1.82], 0.02);
    box(home, [0.8, 1.6, 0.14], material(0x3b5f4b), [0.95, 0.84, 1.85], 0.02);
    for (const [wx, wy, wh] of [[-0.95, 1.5, 0.92], [0, 3.25, 0.6]]) {
      box(home, [1.12, wh + 0.2, 0.1], frame, [wx, wy, 1.82], 0.02);
      const glass = material(0x332a18, { emissive: 0xffb648 });
      windows.push(glass);
      box(home, [0.92, wh, 0.04], glass, [wx, wy, 1.87], 0);
      box(home, [0.06, wh, 0.05], frame, [wx, wy, 1.9], 0);
      box(home, [0.92, 0.06, 0.05], frame, [wx, wy, 1.9], 0);
    }
    street.add(home);
  };
  for (let i = 0; i < 7; i++) {
    house(-5.7, 3 - i * 5.4, Math.PI / 2 - 0.12, walls[i % walls.length], random(0.95, 1.1));
    house(5.7, 1 - i * 5.4, -Math.PI / 2 + 0.12, walls[(i + 2) % walls.length], random(0.95, 1.1));
  }
  for (let i = 0; i < 7; i++) house(-24 + i * 8, -38 - random(0, 6), random(-0.4, 0.4), walls[i % walls.length], random(0.9, 1.3));
  for (let i = 0; i < 30; i++) {
    const tree = new THREE.Group();
    tree.position.set((i % 2 ? 1 : -1) * random(9.5, 22), 0, random(-34, 6));
    tree.scale.setScalar(random(0.9, 1.7));
    box(tree, [0.3, 0.9, 0.3], material(0x4b3226), [0, 0.45, 0]);
    for (let k = 0; k < 3; k++) box(tree, [1.7 - k * 0.45, 0.8, 1.7 - k * 0.45], material(leaf), [0, 1.2 + k * 0.7, 0], 0.16);
    street.add(tree);
  }
  return actor(street);
}

// Light: the sky, one sun with shadows, and a key light that a scene puts beside the face it is about.
const sky = new THREE.HemisphereLight(0xffffff, 0x808080, 1);
const sun = new THREE.DirectionalLight(0xffffff, 2);
sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048);
Object.assign(sun.shadow.camera, { left: -12, right: 12, top: 14, bottom: -6, near: 1, far: 60 });
sun.shadow.bias = -0.0006;
sun.shadow.normalBias = 0.03;
const key = new THREE.PointLight(0xffffff, 0, 14, 1.6);
scene.add(sky, sun, sun.target, key);
const HOURS = { //  background, fog, sky light, sky colour, ground colour, sun, sun colour, sun position, lit windows
  day: [0x8cc6f2, 0.004, 1.15, 0xdceeff, 0x9a94a0, 2.3, 0xffefd2, [8, 14, 12], 0],
  dusk: [0xf0a07a, 0.012, 0.9, 0xffc9a8, 0x5b4a6a, 1.9, 0xffb27a, [-9, 7, 10], 0.9],
  night: [0x0d1433, 0.03, 1.0, 0x93a8ff, 0x2a2f5c, 2.4, 0xc2d2ff, [-7, 13, 9], 1.5],
};
export function light(hour) {
  const [back, fog, strength, above, below, beam, warmth, at, lit] = HOURS[hour];
  scene.background = new THREE.Color(back);
  scene.fog = new THREE.FogExp2(back, fog);
  sky.intensity = strength; sky.color.set(above); sky.groundColor.set(below);
  sun.intensity = beam; sun.color.set(warmth); sun.position.set(...at);
  for (const glass of windows) glass.emissiveIntensity = lit;
}
export function keyLight(at, color = 0xffe2c0, strength = 22) { key.position.set(...at); key.color.set(color); key.intensity = strength; }

// The camera: where it stands, what it looks at, its angle. What it looks at is set above the picture's middle.
export function shoot(from, at, angle = 40) {
  camera.fov = angle;
  camera.position.set(...from);
  camera.lookAt(...at);
  camera.setViewOffset(W, H, 0, LIFT, W, H);
}
export function shake(t, amount) { camera.position.x += amount * Math.sin(t * 90); camera.position.y += amount * Math.cos(t * 77); }

// The film: render.mjs gives the plan cut.py wrote and the shots of scenes.js, then asks for one frame at a time.
export function film(plan, shots) {
  for (const { shot } of plan.shots) if (!shots[shot]) throw new Error(`scenes.js has no function for the shot ${shot}`);
  return (frame) => {
    const now = frame / plan.fps;
    const shot = plan.shots.filter((s) => s.start <= now + 1e-6).at(-1);
    reset();
    shots[shot.shot]({
      t: now - shot.start, // seconds into the shot
      u: clamp((now - shot.start) / shot.length), // 0 to 1 over the shot
      beat: shot.beats, // seconds into the shot of each beat film.json names
      speaking: (line) => plan.lines[line].open[frame - plan.lines[line].frame] === "1", // the mouth follows the voice
    });
    people.forEach((who, i) => who.visible && who.live(now + i * 1.31));
    camera.updateProjectionMatrix();
    composer.render();
    return renderer.domElement.toDataURL("image/jpeg", 0.94);
  };
}
