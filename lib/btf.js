// Server-only helpers for Beyond the Food Review.
// The Supabase service key never reaches the browser: every read and write
// goes through an API route in app/api/btf.

import crypto from 'crypto';

const SUPABASE_URL = process.env.BTF_SUPABASE_URL || 'https://fzmmpazepjkkzotnvptn.supabase.co';
const SERVICE_KEY = process.env.BTF_SUPABASE_SERVICE_KEY;

export { CATEGORIES, MAX_TOTAL, bandFor, kickerFor } from './btf-shared';
import { CATEGORIES } from './btf-shared';

function assertConfigured() {
  if (!SERVICE_KEY) throw new Error('BTF_SUPABASE_SERVICE_KEY is not set');
}

async function rest(path, init = {}) {
  assertConfigured();
  const res = await fetch(`${SUPABASE_URL}/rest/v1/${path}`, {
    ...init,
    headers: {
      apikey: SERVICE_KEY,
      Authorization: `Bearer ${SERVICE_KEY}`,
      'Content-Type': 'application/json',
      ...(init.headers || {}),
    },
    cache: 'no-store',
  });
  if (!res.ok) throw new Error(`Supabase ${res.status}: ${await res.text()}`);
  return res;
}

const COLS = ['id', 'restaurant', 'restaurant_key', 'city', 'visited_on', 'scout_name', 'is_host',
  'total', 'notes', 'created_at', ...CATEGORIES.map((c) => c.key)].join(',');

export async function fetchScores() {
  const res = await rest(`btf_scores?select=${COLS}&approved=is.true&dismissed=is.false&order=total.desc,created_at.desc`);
  return res.json();
}

export async function fetchRestaurant(key) {
  const safe = encodeURIComponent(String(key || '').slice(0, 160));
  const res = await rest(`btf_scores?select=${COLS}&approved=is.true&dismissed=is.false&restaurant_key=eq.${safe}&order=created_at.asc`);
  return res.json();
}

// One entry per restaurant. Every card is kept — the average is only how the
// board is ranked, so two scouts disagreeing stays visible instead of being
// flattened into a single number.
export function groupByRestaurant(rows) {
  const byKey = new Map();
  for (const row of rows) {
    const key = row.restaurant_key || row.restaurant;
    if (!byKey.has(key)) byKey.set(key, { key, restaurant: row.restaurant, city: row.city, cards: [] });
    byKey.get(key).cards.push(row);
  }
  return [...byKey.values()]
    .map((g) => {
      const totals = g.cards.map((c) => c.total);
      const average = Math.round(totals.reduce((a, b) => a + b, 0) / totals.length);
      return { ...g, average, spread: Math.max(...totals) - Math.min(...totals) };
    })
    .sort((a, b) => b.average - a.average || a.restaurant.localeCompare(b.restaurant));
}

// Distinct restaurant names already on the board, for the card's suggestions.
export async function fetchRestaurantNames() {
  const res = await rest('btf_scores?select=restaurant,city&approved=is.true&dismissed=is.false&order=restaurant.asc');
  const seen = new Map();
  for (const r of await res.json()) {
    const label = r.city ? `${r.restaurant} — ${r.city}` : r.restaurant;
    if (!seen.has(label)) seen.set(label, { restaurant: r.restaurant, city: r.city, label });
  }
  return [...seen.values()];
}

// Same scout, same restaurant, same scores, within a few minutes: that is one
// visit submitted twice, not two visits. Returns the existing row if so.
export async function findRecentTwin(row) {
  const since = new Date(Date.now() - 5 * 60 * 1000).toISOString();
  const params = new URLSearchParams({
    select: COLS,
    restaurant: `eq.${row.restaurant}`,
    scout_name: `eq.${row.scout_name}`,
    created_at: `gte.${since}`,
    dismissed: 'is.false',
    order: 'created_at.desc',
    limit: '5',
  });
  if (row.city) params.set('city', `eq.${row.city}`);
  else params.set('city', 'is.null');

  const res = await rest(`btf_scores?${params.toString()}`);
  const recent = await res.json();
  return recent.find((r) => CATEGORIES.every(({ key }) => r[key] === row[key])) || null;
}

export async function insertScore(row) {
  const res = await rest('btf_scores', {
    method: 'POST',
    headers: { Prefer: 'return=representation' },
    body: JSON.stringify(row),
  });
  const [created] = await res.json();
  return created;
}

// --- the scout gate -------------------------------------------------------
// One shared passcode. The cookie holds a hash of it, is httpOnly, and is
// checked on the server, so page source never contains the code itself.

export const GATE_COOKIE = 'btf_scout';
export const HOST_COOKIE = 'btf_host';

function tokenFor(code, salt) {
  if (!code) return null;
  return crypto.createHash('sha256').update(`${salt}:${code}`).digest('hex').slice(0, 32);
}

export function gateToken() {
  return tokenFor(process.env.BTF_PASSCODE, 'btf');
}

// A second code, Rob's. Everything a scout can do, plus approving cards.
// Unset means nobody is host, so the queue simply never shows.
export function hostToken() {
  return tokenFor(process.env.BTF_HOST_PASSCODE, 'btf-host');
}

function sameCode(submitted, code) {
  if (!code || typeof submitted !== 'string') return false;
  const a = Buffer.from(submitted.trim());
  const b = Buffer.from(code);
  return a.length === b.length && crypto.timingSafeEqual(a, b);
}

export function checkPasscode(submitted) {
  // The host code opens the scout gate too, so there is one code to carry.
  return sameCode(submitted, process.env.BTF_PASSCODE)
    || sameCode(submitted, process.env.BTF_HOST_PASSCODE);
}

export function checkHostPasscode(submitted) {
  return sameCode(submitted, process.env.BTF_HOST_PASSCODE);
}

// --- the approval queue ---------------------------------------------------

export async function fetchPending() {
  const res = await rest(`btf_scores?select=${COLS}&approved=is.false&dismissed=is.false&order=created_at.asc`);
  return res.json();
}

// Cards already on the board, as approval targets. A pending card adopts the
// chosen entry's name and city, and the generated key does the merging.
export async function fetchBoardEntries() {
  const res = await rest('btf_scores?select=restaurant,city&approved=is.true&dismissed=is.false&order=restaurant.asc');
  const seen = new Map();
  for (const r of await res.json()) {
    const key = `${r.restaurant}|${r.city || ''}`;
    if (!seen.has(key)) seen.set(key, {
      restaurant: r.restaurant,
      city: r.city,
      label: r.city ? `${r.restaurant} — ${r.city}` : r.restaurant,
    });
  }
  return [...seen.values()];
}

// Removal is a flag, not a delete: a card the host takes off the queue or the
// board stops being visible anywhere but is still on disk, so a mis-tap at the
// end of a long evening is recoverable with one SQL statement.
export async function dismissScore(id) {
  const res = await rest(`btf_scores?id=eq.${encodeURIComponent(id)}`, {
    method: 'PATCH',
    headers: { Prefer: 'return=representation' },
    body: JSON.stringify({ dismissed: true }),
  });
  const [row] = await res.json();
  return row || null;
}

export async function approveScore(id, target) {
  const patch = { approved: true };
  if (target?.restaurant) {
    patch.restaurant = target.restaurant;
    patch.city = target.city || null;
  }
  const res = await rest(`btf_scores?id=eq.${encodeURIComponent(id)}`, {
    method: 'PATCH',
    headers: { Prefer: 'return=representation' },
    body: JSON.stringify(patch),
  });
  const [row] = await res.json();
  return row || null;
}
