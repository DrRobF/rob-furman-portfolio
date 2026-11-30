// The parts of the Beyond the Food Review model that both the server helpers
// and the client components need. No Supabase, no secrets, safe to import
// from a 'use client' file — lib/btf.js is server-only.

export const CATEGORIES = [
  { key: 'shaker', label: 'The Shaker Test', blurb: 'Flow, crust around the holes, whether the pepper is ground or dust.' },
  { key: 'table_condition', label: 'Table Condition', blurb: 'Sticky laminate, crumbs in the seam, wobble, condiment lids.' },
  { key: 'napkin', label: 'Napkin Quality', blurb: 'Thickness, whether it survives one wipe, and how many you had to take.' },
  { key: 'greeting', label: 'Greeting Clock', blurb: 'Seconds from the front door to being acknowledged by a human.' },
  { key: 'order_wait', label: 'Sit-to-Order', blurb: 'How long you sat with a menu before anyone came to take the order.' },
  { key: 'food_wait', label: 'Order-to-Food', blurb: 'Order taken to food on the table, judged against how busy they were.' },
  { key: 'water', label: 'Water Refill Latency', blurb: 'How low the glass gets before anybody notices.' },
  { key: 'menu', label: 'Menu Integrity', blurb: 'Peeling laminate, fingerprints, mystery stickiness.' },
  { key: 'bathroom', label: 'The Bathroom', blurb: 'Soap dispenser, hook on the door, dryer versus sad paper towels.' },
  { key: 'check_exit', label: 'The Check Exit', blurb: 'Fork down to check in hand, and whether anyone had to be flagged.' },
];

export const MAX_TOTAL = CATEGORIES.length * 10;

// The closing line under the big verdict word on a restaurant page. The word is
// the brand; this sentence is the punch. Keep them short enough to read in one beat.
export function kickerFor(score) {
  if (score >= 90) return 'Somebody here checks the shakers before the doors open.';
  if (score >= 80) return 'Not perfect. But somebody is clearly paying attention.';
  if (score >= 70) return 'Nothing here is broken. Nothing here is tended either.';
  if (score >= 60) return 'Nobody checked today, and you can see exactly where.';
  return 'This is not a bad day. This is a policy.';
}

// Ten-point bands, the way a report card reads. An 89 and a 72 are not the same
// restaurant, so they do not get the same word.
export function bandFor(total) {
  if (total >= 90) return 'Immaculate';
  if (total >= 80) return 'Tight Ship';
  if (total >= 70) return 'Coasting';
  if (total >= 60) return 'Neglected';
  return 'Abandon Ship';
}
