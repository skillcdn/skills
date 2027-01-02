// The shots of the example film, one function a shot, named as film.json names them. Rewrite this file for your
// film and keep the shape: say the hour, show who is there, pose them from t and u, place the camera last.
// Each is given { t, u, beat, speaking }: seconds into the shot, 0 to 1 over it, its beats, who is speaking now.
// A change of camera is another shot of film.json, never an "if" on the time in here: the caption knows only the first.
import * as THREE from "three";
import { actor, box, ease, keyLight, light, material, mix, person, picture, shake, shoot, snap, town } from "./stage.js";

const street = town();
const hero = person({ top: 0xe8643c, pants: 0x3b4a6b, shoe: 0xffffff, style: "mop" });
const baker = person({ top: 0xf3ead8, pants: 0x6b4a3a, hair: 0x6a6a72, style: "bald" });
const crowd = [0xc0392b, 0x2e6fb7, 0xf2b134, 0x3a9a6b, 0x8a5fbf].map((top, i) =>
  person({ top, hair: [0x3a2018, 0x1d1a20, 0x5a3a20][i % 3], style: ["bob", "mop", "bald"][i % 3] }));
const rocks = crowd.map((_, i) => actor(box(null, [0.86, 0.6, 0.62], material([0x8d8f98, 0x777a85][i % 2]), [0, 0, 0], 0.16)));

// A mug, with a word on its front set in the film's font.
function mug(color, word = "") {
  const cup = new THREE.Group();
  const label = picture(512, 320, (g, w, h) => {
    g.fillStyle = `#${new THREE.Color(color).getHexString()}`;
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#3a2018";
    g.font = "104px Film";
    g.textAlign = "center";
    g.textBaseline = "middle";
    g.fillText(word, w / 2, h / 2, w - 30);
  });
  cup.add(new THREE.Mesh(new THREE.CylinderGeometry(0.19, 0.17, 0.36, 32), material(color)));
  cup.add(new THREE.Mesh(new THREE.CylinderGeometry(0.193, 0.175, 0.3, 32, 1, true, -1.25, 2.5), material(0xffffff, { map: label })));
  cup.add(new THREE.Mesh(new THREE.TorusGeometry(0.12, 0.035, 10, 20).translate(0.22, 0, 0), material(color)));
  return actor(cup);
}
const decaf = mug(0xf4f1ea, "decaf");
const stayput = mug(0xffe14a);

// Somebody in the air: turning slowly, arms and legs loose.
function adrift(who, at, t, phase = 0) {
  who.visible = true;
  who.position.set(at[0], at[1] + 0.12 * Math.sin(t * 2 + phase), at[2]);
  who.rotation.set(0.25 * Math.sin(t + phase), 0.3 * Math.sin(t * 0.8 + phase), 0.35 * Math.sin(t * 0.9 + phase));
  who.armL.rotation.z = -1.5 - 0.3 * Math.sin(t * 5 + phase);
  who.armR.rotation.z = 1.5 + 0.3 * Math.sin(t * 5 + phase);
  who.legL.rotation.x = 0.5 * Math.sin(t * 4 + phase);
  who.legR.rotation.x = -who.legL.rotation.x;
}
// The baker on the ground with the white mug held out; turn 0 hides its word, 1 shows it.
function holding(turn, up = 0) {
  street.visible = baker.visible = decaf.visible = true;
  baker.position.y = up;
  baker.armR.rotation.set(-1.35, 0, -0.35);
  decaf.position.set(0.42, 1.55 + up, 0.95);
  decaf.rotation.y = mix(2.6, 0.1, turn);
}

export default {
  // The first frame is a face two thirds as wide as the picture, already doing the forbidden thing.
  yawn({ t, u, beat }) {
    light("dusk");
    street.visible = hero.visible = true;
    hero.look(t < beat.yawn ? "sleepy" : "yawn");
    hero.head.rotation.x = -0.22 * ease(t, beat.yawn, beat.yawn + 0.4);
    hero.armR.rotation.set(-2.3 * ease(t, 0, 0.4), 0, -0.25);
    keyLight([-1.5, 3.4, 3], 0xffe2c0, 10);
    shoot([0.25, 2.1, mix(2.75, 2.5, u)], [0, 1.95, 0], 40);
  },
  // The rule happens: pulled up off the street, seen from the ground.
  lift({ t, beat }) {
    light("dusk");
    street.visible = hero.visible = true;
    const up = Math.max(0, t - beat.go);
    hero.position.y = 2.6 * up * up;
    hero.look(up > 0 ? "scared" : "yawn");
    hero.armL.rotation.z = mix(0, -2.5, snap(t, beat.go, beat.go + 0.2));
    hero.armR.rotation.z = -hero.armL.rotation.z;
    hero.legL.rotation.x = up ? 0.7 * Math.sin(t * 30) : 0;
    hero.legR.rotation.x = -hero.legL.rotation.x;
    keyLight([-2, 3, 4], 0xffe2c0, 14);
    shoot([0.9, 0.7, 5.4], [0, 1.5 + 1.9 * up * up, 0], 44);
    if (up && up < 0.35) shake(t, 0.06 * (1 - up / 0.35));
  },
  // How the town lives with it: everybody hugs a rock, and the one who yawns gets no further than the rock allows.
  rocks({ t, u, beat }) {
    light("day");
    street.visible = true;
    crowd.forEach((who, i) => {
      const tug = i === 2 ? snap(t, beat.tug, beat.tug + 0.2) * (1 - ease(t, beat.tug + 0.25, beat.tug + 0.5)) : 0;
      const step = Math.sin(t * 9 + i * 2);
      who.visible = rocks[i].visible = true;
      who.position.set(-3 + i * 1.5, 0.32 * tug + Math.abs(step) * 0.05, i % 2 ? -0.6 : 0.4);
      who.look(i === 2 ? (tug > 0.05 ? "yawn" : "sleepy") : ["stern", "calm"][i % 2]);
      who.rotation.z = 0.05 * step;
      who.armL.rotation.x = who.armR.rotation.x = -1.15 + 0.3 * tug;
      rocks[i].position.set(who.position.x, 1.36 + 0.1 * tug + Math.abs(step) * 0.04, who.position.z + 0.72);
      rocks[i].rotation.z = 0.06 * step;
    });
    shoot([mix(-0.9, 0.6, u), 2.1, mix(7.0, 6.2, u)], [0, 1.5, 0], 40);
  },
  // The exception: one person stands on the ground with a mug while the others drift behind.
  calm({ t, u, speaking }) {
    light("dusk");
    holding(0);
    baker.look("soft", speaking("baker"));
    adrift(crowd[0], [-1.9, 0.2, -3.6], t);
    adrift(crowd[1], [2.0, 0.6, -5], t, 2);
    keyLight([-1.6, 3, 3], 0xffe2c0, 10);
    shoot([0.5, 2.0, mix(4.5, 4.0, u)], [0.1, 1.62, 0], 40);
  },
  // The turn begins: a floating face drops in upside down, and the mug shows its word.
  tell({ t, beat, speaking }) {
    light("dusk");
    holding(snap(t, beat.turn, beat.turn + 0.3));
    hero.visible = true;
    baker.look(t < beat.turn + 0.2 ? "calm" : "worry");
    baker.head.rotation.y = 0.5 * snap(t, beat.drop, beat.drop + 0.25);
    hero.rotation.z = Math.PI + 0.06 * Math.sin(t * 3);
    hero.position.set(1.12, mix(7, 4.2, snap(t, beat.drop, beat.drop + 0.25)), 0.35);
    hero.look("calm", speaking("hero"));
    keyLight([0.4, 3.2, 3.6], 0xffe2c0, 10);
    shoot([0.75, 2.15, 4.5], [0.62, 1.6, 0], 40);
  },
  // The twist, in silence: the one who thought they were safe leaves the ground.
  feet({ t, beat }) {
    light("dusk");
    const up = Math.max(0, t - beat.go);
    const high = 1.5 * up * up;
    holding(1, high);
    decaf.rotation.y = -0.35;
    baker.look(up > 0 ? "scared" : "worry");
    baker.armL.rotation.z = mix(0, -2.4, snap(t, beat.go, beat.go + 0.25));
    baker.legL.rotation.x = up ? 0.6 * Math.sin(t * 26) : 0;
    baker.legR.rotation.x = -baker.legL.rotation.x;
    keyLight([-1.8, 2.6, 4], 0xffe2c0, 14);
    shoot([-0.8, 0.35, 5.2], [0.1, 1.4 + 0.75 * high, 0], 44);
  },
  // The end: both on the ground, the product in front, its name over them.
  end({ t, u }) {
    light("dusk");
    street.visible = baker.visible = hero.visible = stayput.visible = true;
    for (const [who, x] of [[baker, -0.95], [hero, 0.95]]) {
      who.position.set(x, 0, -0.6);
      who.rotation.y = -x * 0.25;
      who.look("soft");
      who.head.rotation.z = 0.06 * Math.sin(t * 3 + x);
    }
    stayput.scale.setScalar(3.4);
    stayput.position.set(0, 0.75, 1.2);
    stayput.rotation.y = 0.35 * Math.sin(t * 1.6);
    keyLight([-1.5, 3.2, 4], 0xffe2c0, 12);
    shoot([0, 2.0, mix(6.4, 6.0, u)], [0, 1.45, 0], 40);
  },
};
