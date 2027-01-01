// The choices above the list: which exercises it shows, and under which headings. Planned exercises have only a name, so a filter leaves them out.
const GROUPS = [   // a muscle group and how the ids of its muscles begin
  ["Chest", "pectoralis"],
  ["Shoulders", "deltoid", "supraspinatus", "infraspinatus", "teres_minor", "subscapularis"],
  ["Upper back", "latissimus", "trapezius", "rhomboids", "teres_major", "serratus", "levator_scapulae", "thoracic"],
  ["Lower back", "erector_spinae", "deep_spinal", "quadratus_lumborum"],
  ["Neck", "sternocleidomastoid", "scalenes", "splenius", "semispinalis", "infrahyoid"],
  ["Biceps", "biceps_brachii", "brachialis", "brachioradialis", "coracobrachialis"],
  ["Triceps", "triceps", "anconeus"],
  ["Forearms and grip", "flexor_carpi", "palmaris", "flexor_digitorum_superficialis", "flexor_digitorum_profundus", "flexor_pollicis", "extensor_carpi", "extensor_digitorum", "pronator", "supinator", "thumb", "thenar"],
  ["Abs and sides", "rectus_abdominis", "external_oblique", "internal_oblique", "transversus", "intercostals"],
  ["Hip flexors", "iliacus", "psoas", "sartorius"],
  ["Glutes and hips", "gluteus", "tensor", "piriformis", "deep_hip"],
  ["Quads", "rectus_femoris", "vastus"],
  ["Hamstrings", "biceps_femoris", "semitendinosus", "semimembranosus"],
  ["Inner thighs", "adductor_longus", "adductor_brevis", "adductor_magnus", "gracilis", "pectineus"],
  ["Calves", "gastrocnemius", "soleus", "popliteus", "tibialis_posterior", "fibularis"],
  ["Shins and feet", "tibialis_anterior", "extensor_digitorum_longus", "extensor_hallucis", "flexor_hallucis", "flexor_digitorum_longus", "flexor_digitorum_brevis"]];
const NONE = "Other", LATER = "Not made yet";
// The longest beginning wins: extensor_digitorum_longus is in the shin, extensor_digitorum in the forearm
const START = GROUPS.flatMap(([name, ...ids]) => ids.map((id) => [id, name])).sort((a, b) => b[0].length - a[0].length);
export const groupOf = (id) => START.find(([s]) => id.startsWith(s))?.[1];
// The groups an exercise is about: its main work, or what it stretches. Helping and steadying muscles count only when there is nothing else, as in a wall sit.
const about = new WeakMap();
export function muscleGroups(e) {
  if (!about.has(e)) { const { drives = [], stretched = [], assists = [], holds = [] } = e.muscles ?? {}, main = [...drives, ...stretched];
    about.set(e, [...new Set((main.length ? main : [...assists, ...holds]).map(groupOf).filter(Boolean))]); }
  return about.get(e);
}
// In this exercise the group is only stretched: the figure shows it in blue
export const stretched = (e, m) => !(e.muscles.drives ?? []).some((id) => groupOf(id) === m) && (e.muscles.stretched ?? []).some((id) => groupOf(id) === m);
export const TYPES = ["Dumbbell", "Barbell", "Kettlebell", "Resistance band", "Suspension trainer", "Bodyweight", "Yoga and stretching"];
export const MUSCLES = GROUPS.map(([name]) => name);
export const filtered = (want) => !!(want.type || want.muscle || want.bench);
export function fits(e, want) {
  if (!filtered(want)) return true;
  if (!e.status) return false;
  return (!want.type || e.group === want.type) && (!want.muscle || muscleGroups(e).includes(want.muscle)) && (!want.bench || e.equipment.includes("bench") === (want.bench === "yes"));
}
// The exercises under their headings, in order; within a heading they keep the order they come in (A to Z)
export function sections(list, sort) {
  const head = sort === "type" ? (e) => (e.status ? e.group : LATER) : sort === "muscle" ? (e) => (e.status ? muscleGroups(e)[0] ?? NONE : LATER) : (e) => (/^[a-z]/i.test(e.title) ? e.title[0].toUpperCase() : "0–9");
  const order = sort === "type" ? [...TYPES, LATER] : sort === "muscle" ? [...MUSCLES, NONE, LATER] : null, out = new Map();
  for (const e of list) { const h = head(e); if (!out.has(h)) out.set(h, []); out.get(h).push(e); }
  const place = (h) => { const i = order.indexOf(h); return i < 0 ? order.length : i; };
  return order ? [...out].sort((a, b) => place(a[0]) - place(b[0])) : [...out];
}
