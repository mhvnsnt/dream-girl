// Dream Girl Wave 2 — real names/items remap. Muse Fringe, Dec 26.
// File-given only: every name/item below cites the repo file it came from.
// No commercial assets/code. Wave 1 demoDefs are left untouched (additive).
export const CAST = [
  { name: 'Tammy Fudo', sourcePath: 'README.md' },
  { name: 'Janae Vanenburg II', sourcePath: 'README.md' },
  { name: 'FREAKYT', sourcePath: 'README.md' },
  { name: 'Quezada Christopher', sourcePath: 'README.md' },
  { name: 'OZZIE BLACKHEART', sourcePath: 'README.md' },
  { name: 'Montray Brooks', sourcePath: 'README.md' },
  { name: 'Boochie Boo', sourcePath: 'README.md' },
  { name: 'Terico Vega', sourcePath: 'README.md' },
];

// Calendar hooks mapped from file-given episode/cast material. Scheduling a
// hook on a game day is a game mapping, not new canon (see canonNote).
export const realEvents = [
  { id: 'quezada-morning', day: 1, phase: 'morning', character: 'Quezada Christopher',
    title: 'Quezada Christopher — cut101-quezada-morning',
    sourcePath: 'episodes/ep01/cut101-quezada-morning',
    canonNote: 'Episode 1 cut name from repo; day/phase is the calendar mapping.' },
  { id: 'tammy-colour-reveal', day: 1, phase: 'evening', character: 'Tammy Fudo',
    title: 'Tammy Fudo — cut001r-tammy-puppet',
    sourcePath: 'episodes/ep01/cut001r-tammy-puppet',
    canonNote: 'Episode 1 cut name from repo; day/phase is the calendar mapping.' },
  { id: 'montray-skateboarder', day: 2, phase: 'afternoon', character: 'Montray Brooks',
    title: 'Montray Brooks — the skateboarder (#universityofskate)',
    sourcePath: 'cast-refs/montray-brooks-fullbody-1.jpg',
    canonNote: 'Cast description from README.md; day/phase is the calendar mapping.' },
  { id: 'ozzie-forms', day: 3, phase: 'night', character: 'OZZIE BLACKHEART',
    title: 'OZZIE BLACKHEART — BASE -> #BEAUWAY -> #DEADBEAU',
    sourcePath: 'cast-refs/dion-blackhart-form-wigged.jpg',
    canonNote: 'Form names from README.md; day/phase is the calendar mapping.' },
  { id: 'janae-enters', day: 5, phase: 'morning', character: 'Janae Vanenburg II',
    title: 'Janae Vanenburg II enters',
    sourcePath: 'cast-refs/janae-vanenburg-face-1.png',
    canonNote: 'README.md: enters around episode 5; day 5 mirrors that number as a game mapping only.' },
];

// Wardrobe: ids/labels taken from his file names; artPath is his existing art,
// displayed sharp/contain by sharpArt.js, never redrawn or replaced here.
export const realWardrobe = [
  { id: 'tammy-pinkhair-bunnyhat', slot: 'hair', character: 'Tammy Fudo',
    label: 'tammy-wardrobe3-pinkhair-bunnyhat',
    artPath: 'designs/tammy-wardrobe3-pinkhair-bunnyhat-OWNER-20261111.jpg' },
  { id: 'tammy-blackhair', slot: 'hair', character: 'Tammy Fudo',
    label: 'tammy-wardrobe1-blackhair-horrorbikini',
    artPath: 'designs/tammy-wardrobe1-blackhair-horrorbikini-OWNER-20261111.jpg' },
  { id: 'tammy-redhair-hearttop', slot: 'top', character: 'Tammy Fudo',
    label: 'tammy-wardrobe9-redhair-hearttop-v1',
    artPath: 'designs/tammy-wardrobe9-redhair-hearttop-v1.png' },
  { id: 'tammy-greentee-fishnet', slot: 'top', character: 'Tammy Fudo',
    label: 'tammy-sheet10-greentee-fishnet-rigsheet-v1',
    artPath: 'designs/tammy-sheet10-greentee-fishnet-rigsheet-v1.jpg' },
  { id: 'terico-hoodie', slot: 'top', character: 'Terico Vega',
    label: 'terico-vega-real-hoodie',
    artPath: 'cast-refs/terico-vega-real-hoodie.png' },
  { id: 'tammy-pinkminidress', slot: 'bottom', character: 'Tammy Fudo',
    label: 'tammy-sheet13-pinkminidress-rigsheet-v1',
    artPath: 'designs/tammy-sheet13-pinkminidress-rigsheet-v1.jpg' },
  { id: 'tammy-gothfishnet', slot: 'bottom', character: 'Tammy Fudo',
    label: 'tammy-sheet14-gothfishnet-rigsheet-v1',
    artPath: 'designs/tammy-sheet14-gothfishnet-rigsheet-v1.jpg' },
  { id: 'akafuyu-skirt', slot: 'bottom', character: 'Akafuyu',
    label: 'akafuyu-skirt-v1',
    artPath: 'designs/work/akafuyu-refs/akafuyu-skirt-v1.png' },
  { id: 'akafuyu-legwarmers-boots', slot: 'shoes', character: 'Akafuyu',
    label: 'akafuyu-legwarmers-boots-v1',
    artPath: 'designs/pieces/akafuyu-legwarmers-boots-v1.webp' },
  { id: 'boochie-shoe', slot: 'shoes', character: 'Boochie Boo',
    label: 'DG_BOOCHIE_FRONT_SHOE_L',
    artPath: 'episodes/ep01/boochie-puppet/pieces/FRONT/DG_BOOCHIE_FRONT_SHOE_L.png' },
  { id: 'tammy-pink-catears', slot: 'accessory', character: 'Tammy Fudo',
    label: 'tammy-fudo-pink-catears-2022',
    artPath: 'cast-refs/tammy-fudo-pink-catears-2022.png' },
  { id: 'tammy-fishnet-cap', slot: 'accessory', character: 'Tammy Fudo',
    label: 'tammy-wardrobe7-fishnet-cap-v1',
    artPath: 'designs/tammy-wardrobe7-fishnet-cap-v1.png' },
  { id: 'montray-glasses', slot: 'accessory', character: 'Montray Brooks',
    label: 'montray-brooks-style-glasses',
    artPath: 'cast-refs/montray-brooks-style-glasses.jpg' },
  { id: 'montray-skateboard-pink', slot: 'accessory', character: 'Montray Brooks',
    label: 'DG_MONTRAY_PROP_SKATEBOARD_PINK',
    artPath: 'episodes/ep01/montray-puppet/pieces/DG_MONTRAY_PROP_SKATEBOARD_PINK.png' },
  { id: 'janae-buckle-pinkcrown', slot: 'accessory', character: 'Janae Vanenburg II',
    label: 'janae-buckle-pinkcrown',
    artPath: 'cast-refs/janae-buckle-pinkcrown.png' },
];

export const realDefs = { startDay: 1, events: realEvents, wardrobe: realWardrobe };

// Presentation target, in his universe (docs/VISION.md + README.md). This is a
// quality bar for original UI/cutscene presentation, not copied commercial UI.
export const PRESENTATION = {
  qualityTarget: 'Persona/anime quality target in his universe',
  packaging: 'pink, ribbons, diary you watch (README.md)',
  intro: 'black-and-white manga drawings over moving pink backgrounds; episode pulls into full color (README.md)',
  structure: 'side characters carry the show; Tammy Fudo is the mystery lead, diary pages and glimpses (docs/VISION.md)',
  linework: 'cute but very detailed linework (docs/VISION.md)',
  artRule: 'sharp, never squeezed or blurry: contain-fit, preserve aspect, never upscale past natural resolution',
  sourcePaths: ['README.md', 'docs/VISION.md'],
};
