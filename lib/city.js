// Shared by the scorecard and the submit route.
// btf_scores.restaurant_key is a generated column built from restaurant + city,
// so "Vero beach fl", "Vero Beach, FL" and "Vero Beach" would otherwise be
// three different restaurants on the leaderboard. One spelling wins.

const STATES = new Set([
  'al', 'ak', 'az', 'ar', 'ca', 'co', 'ct', 'de', 'fl', 'ga', 'hi', 'id', 'il',
  'in', 'ia', 'ks', 'ky', 'la', 'me', 'md', 'ma', 'mi', 'mn', 'ms', 'mo', 'mt',
  'ne', 'nv', 'nh', 'nj', 'nm', 'ny', 'nc', 'nd', 'oh', 'ok', 'or', 'pa', 'ri',
  'sc', 'sd', 'tn', 'tx', 'ut', 'vt', 'va', 'wa', 'wv', 'wi', 'wy', 'dc',
]);

const STATE_NAMES = [
  'alabama', 'alaska', 'arizona', 'arkansas', 'california', 'colorado',
  'connecticut', 'delaware', 'florida', 'georgia', 'hawaii', 'idaho',
  'illinois', 'indiana', 'iowa', 'kansas', 'kentucky', 'louisiana', 'maine',
  'maryland', 'massachusetts', 'michigan', 'minnesota', 'mississippi',
  'missouri', 'montana', 'nebraska', 'nevada', 'new hampshire', 'new jersey',
  'new mexico', 'new york', 'north carolina', 'north dakota', 'ohio',
  'oklahoma', 'oregon', 'pennsylvania', 'rhode island', 'south carolina',
  'south dakota', 'tennessee', 'texas', 'utah', 'vermont', 'virginia',
  'washington', 'west virginia', 'wisconsin', 'wyoming',
  'district of columbia',
// Longest first, so "west virginia" is tried before "virginia".
].sort((a, b) => b.length - a.length);

export function tidyCity(raw) {
  let v = String(raw || '').replace(/\s+/g, ' ').trim().replace(/[,\s]+$/, '');
  if (!v) return '';

  // A trailing full state name, but never the whole value: "New York" and
  // "Washington" are cities too.
  const low = v.toLowerCase();
  for (const name of STATE_NAMES) {
    if (low.length > name.length && low.endsWith(` ${name}`)) {
      v = v.slice(0, v.length - name.length - 1).replace(/[,\s]+$/, '');
      break;
    }
  }

  const parts = v.split(/[,\s]+/).filter(Boolean);
  if (parts.length > 1 && STATES.has(parts[parts.length - 1].toLowerCase().replace(/\./g, ''))) {
    parts.pop();
  }
  return parts
    .join(' ')
    .toLowerCase()
    .replace(/\b[a-z]/g, (c) => c.toUpperCase());
}
