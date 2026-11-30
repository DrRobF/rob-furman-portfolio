'use client';

import { useEffect, useMemo, useRef, useState } from 'react';
import s from '../btf.module.css';
import { tidyCity } from '../../../lib/city';

const CATEGORIES = [
  { key: 'shaker', label: 'The Shaker Test', hint: 'Flow, crust, ground pepper or dust. Shake onto a dark napkin.' },
  { key: 'table_condition', label: 'Table Condition', hint: 'Sticky laminate, crumbs in the seam, wobble, condiment lids.' },
  { key: 'napkin', label: 'Napkin Quality', hint: 'Does it survive one wipe, or did you need three?' },
  { key: 'greeting', label: 'Greeting Clock', hint: 'Seconds from door to acknowledgment. Time it.' },
  { key: 'order_wait', label: 'Sit-to-Order', hint: 'Sat down to order taken. Start the clock when you sit.' },
  { key: 'food_wait', label: 'Order-to-Food', hint: 'Order taken to food on the table. Allow for how busy they were.' },
  { key: 'water', label: 'Water Refill Latency', hint: 'How low the glass gets before anybody notices.' },
  { key: 'menu', label: 'Menu Integrity', hint: 'Peeling laminate, fingerprints, mystery stickiness.' },
  { key: 'bathroom', label: 'The Bathroom', hint: 'Soap, hook on the door, dryer vs. sad paper towels. Score from memory.' },
  { key: 'check_exit', label: 'The Check Exit', hint: 'Fork down to check in hand, and whether you had to flag anyone.' },
];

const MAX = CATEGORIES.length * 10;

// The leaderboard groups cards by a key Postgres generates from the name and
// the city, so "Toro Japanese" and "Toro Japanese Steakhouse" become two
// restaurants. Catch the near miss while it is still a text field.
function norm(v) {
  return String(v || '').toLowerCase().replace(/[^a-z0-9]+/g, '');
}

function editDistance(a, b) {
  if (a === b) return 0;
  let prev = Array.from({ length: b.length + 1 }, (_, i) => i);
  for (let i = 1; i <= a.length; i += 1) {
    const row = [i];
    for (let j = 1; j <= b.length; j += 1) {
      row[j] = Math.min(
        prev[j] + 1,
        row[j - 1] + 1,
        prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)
      );
    }
    prev = row;
  }
  return prev[b.length];
}

// A suggestion, not a correction: one obvious candidate or nothing.
function nearMatch(typed, known) {
  const t = norm(typed);
  if (t.length < 4) return null;
  const hits = known.filter((k) => {
    const n = norm(k.restaurant);
    if (!n || n === t) return false;
    if (n.startsWith(t) || t.startsWith(n)) return true;
    if (n.includes(t) || t.includes(n)) return true;
    return editDistance(t, n) <= 2;
  });
  return hits.length === 1 ? hits[0] : null;
}

function band(total, count) {
  if (count < CATEGORIES.length) return `${CATEGORIES.length - count} to go`;
  if (total >= 90) return 'Immaculate — rare air';
  if (total >= 70) return 'Solid. They care.';
  if (total >= 50) return 'Mixed bag — usable video';
  if (total >= 30) return 'Rough. Good content.';
  return 'Call the health department';
}

export function Card({ known = [] }) {
  const [scores, setScores] = useState({});
  const [restaurant, setRestaurant] = useState('');
  const [city, setCity] = useState('');
  const [visitedOn, setVisitedOn] = useState('');
  const [scoutName, setScoutName] = useState('');
  const [notes, setNotes] = useState('');
  const [state, setState] = useState({ kind: 'idle', msg: '' });
  const [needsCode, setNeedsCode] = useState(false);
  const [code, setCode] = useState('');
  const posting = useRef(false);

  const isHost = /^(dr\.?\s*)?rob\b/i.test(scoutName.trim());

  // Whoever used this phone last stays filled in, so nobody has to remember
  // which card is "theirs".
  useEffect(() => {
    try {
      const saved = localStorage.getItem('btf_scored_by');
      if (saved) setScoutName(saved);
    } catch {
      /* private browsing, no harm */
    }
  }, []);

  useEffect(() => {
    if (!restaurant && Object.keys(scores).length === 0) return;
    try {
      localStorage.setItem(
        'btf_draft',
        JSON.stringify({ restaurant, city, visitedOn, notes, scores })
      );
    } catch {
      /* ignore */
    }
  }, [restaurant, city, visitedOn, notes, scores]);

  useEffect(() => {
    try {
      const d = JSON.parse(localStorage.getItem('btf_draft') || 'null');
      if (!d) return;
      setRestaurant(d.restaurant || '');
      setCity(d.city || '');
      setVisitedOn(d.visitedOn || '');
      setNotes(d.notes || '');
      setScores(d.scores || {});
    } catch {
      /* ignore */
    }
  }, []);

  function clearDraft() {
    try {
      localStorage.removeItem('btf_draft');
    } catch {
      /* ignore */
    }
  }

  function rememberName(value) {
    setScoutName(value);
    try {
      localStorage.setItem('btf_scored_by', value);
    } catch {
      /* ignore */
    }
  }

  const { total, count } = useMemo(() => {
    const vals = Object.values(scores).filter((v) => typeof v === 'number');
    return { total: vals.reduce((a, b) => a + b, 0), count: vals.length };
  }, [scores]);

  function tap(key, n) {
    setScores((prev) => {
      const next = { ...prev };
      if (next[key] === n) delete next[key];
      else next[key] = n;
      return next;
    });
  }

  function reset() {
    setScores({});
    setRestaurant('');
    setCity('');
    setVisitedOn('');
    setNotes('');
    clearDraft();
    // scoutName deliberately survives a reset — same person, next restaurant.
    setState({ kind: 'idle', msg: '' });
  }

  const match = known.find(
    (k) => k.restaurant.trim().toLowerCase() === restaurant.trim().toLowerCase()
  );

  const suggestion = useMemo(
    () => (match ? null : nearMatch(restaurant, known)),
    [match, restaurant, known]
  );

  // Cities already on the board, so nobody has to spell one the same way twice.
  const cities = useMemo(() => {
    const seen = new Set();
    for (const k of known) {
      const c = tidyCity(k.city);
      if (c) seen.add(c);
    }
    return [...seen].sort();
  }, [known]);

  function pickRestaurant(value) {
    setRestaurant(value);
    const hit = known.find((k) => k.restaurant.trim().toLowerCase() === value.trim().toLowerCase());
    if (hit?.city && !city.trim()) setCity(hit.city);
  }

  // Take the board's spelling and its city, so the generated key lines up.
  function acceptSuggestion() {
    if (!suggestion) return;
    setRestaurant(suggestion.restaurant);
    if (suggestion.city) setCity(suggestion.city);
    setState({ kind: 'idle', msg: '' });
  }

  async function submit() {
    // A second tap before the first request lands used to post the card twice.
    if (posting.current) return;
    setNeedsCode(false);
    if (!restaurant.trim()) return setState({ kind: 'err', msg: 'Restaurant name first.' });
    const tidied = tidyCity(city);
    if (!tidied) {
      return setState({
        kind: 'err',
        msg: 'City too — the leaderboard groups by name and city, so a blank one splits the restaurant in two.',
      });
    }
    if (tidied !== city) setCity(tidied);
    if (!scoutName.trim()) return setState({ kind: 'err', msg: 'Put your name in "Scored by" so the card gets credited.' });
    if (count < CATEGORIES.length) {
      const missing = CATEGORIES.filter((c) => scores[c.key] == null).map((c) => c.label);
      return setState({
        kind: 'err',
        msg: `Still unscored: ${missing.join(', ')}.`,
      });
    }

    posting.current = true;
    setState({ kind: 'busy', msg: 'Posting to the leaderboard…' });
    try {
      const res = await fetch('/api/btf/submit', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          restaurant, city: tidied, visited_on: visitedOn, scout_name: scoutName, is_host: isHost, notes, ...scores,
        }),
      });
      const data = await res.json().catch(() => ({}));
      if (res.ok && data.ok) {
        clearDraft();
        setState({
          kind: 'ok',
          msg: data.queued
            ? `Sent to Rob — ${restaurant.trim()} scored ${total}/${MAX}. It goes on the board once he approves it.`
            : `Posted — ${restaurant.trim()} scored ${total}/${MAX}.`,
        });
        setTimeout(reset, 2600);
      } else if (res.status === 401) {
        // The card is safe on the device; re-enter the code and post again.
        setNeedsCode(true);
        setState({ kind: 'err', msg: 'Your scout code has expired. Enter it again — your card is saved.' });
      } else {
        setState({ kind: 'err', msg: data.error || 'Could not save. Your card is saved, try again.' });
      }
    } catch {
      setState({ kind: 'err', msg: 'Could not reach the server. Your card is saved, try again.' });
    } finally {
      posting.current = false;
    }
  }

  async function reauth() {
    const res = await fetch('/api/btf/gate', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ passcode: code }),
    });
    if (res.ok) {
      setNeedsCode(false);
      setCode('');
      submit();
    } else {
      setState({ kind: 'err', msg: 'That code did not work.' });
    }
  }

  return (
    <div>
      <div className={s.fields}>
        <div>
          <label className={s.label} htmlFor="btf-rest">Restaurant</label>
          <input
            id="btf-rest"
            className={s.input}
            list="btf-known"
            autoComplete="off"
            value={restaurant}
            onChange={(e) => pickRestaurant(e.target.value)}
            placeholder="Name"
          />
          <datalist id="btf-known">
            {known.map((k) => <option key={k.label} value={k.restaurant} />)}
          </datalist>
          {match ? (
            <p className={s.matchHint}>
              Already on the board{match.city ? ` in ${match.city}` : ''} — this will join it.
            </p>
          ) : null}
          {suggestion ? (
            <p className={s.matchHint}>
              Did you mean{' '}
              <button type="button" className={s.suggestBtn} onClick={acceptSuggestion}>
                {suggestion.label}
              </button>
              ? Posting as typed starts a separate entry.
            </p>
          ) : null}
        </div>
        <div>
          <label className={s.label} htmlFor="btf-city">City</label>
          <input
            id="btf-city"
            className={s.input}
            list="btf-cities"
            autoComplete="off"
            value={city}
            onChange={(e) => setCity(e.target.value)}
            onBlur={() => setCity((v) => tidyCity(v))}
            placeholder="Type or pick a town"
          />
          <datalist id="btf-cities">
            {cities.map((c) => <option key={c} value={c} />)}
          </datalist>
          {city.trim() && tidyCity(city) !== city.trim() ? (
            <p className={s.matchHint}>Will be saved as {tidyCity(city)}.</p>
          ) : null}
        </div>
        <div>
          <label className={s.label} htmlFor="btf-date">Visited</label>
          <input id="btf-date" className={s.input} type="date" value={visitedOn}
            onChange={(e) => setVisitedOn(e.target.value)} />
        </div>
        <div>
          <label className={s.label} htmlFor="btf-scout">Scored by</label>
          <input id="btf-scout" className={s.input} value={scoutName}
            onChange={(e) => rememberName(e.target.value)} placeholder="Your name" />
        </div>
      </div>

      {CATEGORIES.map((c, i) => (
        <div className={s.catBlock} key={c.key}>
          <div className={s.catHead}>
            <span className={s.catNum}>{String(i + 1).padStart(2, '0')}</span>
            <span className={s.catTitle}>{c.label}</span>
          </div>
          <p className={s.catBlurb}>{c.hint}</p>
          <div className={s.pips}>
            {Array.from({ length: 10 }, (_, k) => k + 1).map((n) => {
              const picked = scores[c.key];
              const cls = [s.pip, picked === n ? s.pipOn : '', picked != null && n < picked ? s.pipUnder : '']
                .filter(Boolean).join(' ');
              return (
                <button type="button" key={n} className={cls} aria-pressed={picked === n}
                  aria-label={`${c.label}: ${n} of 10`} onClick={() => tap(c.key, n)}>
                  {n}
                </button>
              );
            })}
          </div>
        </div>
      ))}

      <div style={{ marginTop: 16 }}>
        <label className={s.label} htmlFor="btf-notes">
          {isHost ? 'Notes for the voiceover' : 'Anything worth mentioning'}
        </label>
        <textarea id="btf-notes" className={s.textarea} value={notes}
          onChange={(e) => setNotes(e.target.value)}
          placeholder={isHost
            ? 'The one detail that makes this video.'
            : 'The detail Rob should mention on camera.'} />
      </div>

      {state.msg ? (
        <div className={state.kind === 'ok' ? s.statusOk : s.statusErr} role="status" aria-live="polite">
          {state.msg}
          {needsCode ? (
            <div className={s.reauth}>
              <input
                className={s.input}
                type="password"
                value={code}
                autoComplete="off"
                placeholder="Scout code"
                onChange={(e) => setCode(e.target.value)}
              />
              <button type="button" className={s.btn} onClick={reauth}>
                Unlock and post
              </button>
            </div>
          ) : null}
        </div>
      ) : null}

      <div className={s.totalBar}>
        <div>
          <div className={s.totalLab}>Score</div>
          <div className={s.totalBig}>
            {total}
            <span className={s.scoreOut}>/{MAX}</span>
          </div>
        </div>
        <div className={s.band} style={{ marginLeft: 14 }}>{band(total, count)}</div>
        <div className={s.totalRight}>
          <button type="button" className={`${s.btn} ${s.btnGhost}`} onClick={reset}>Clear</button>
          <button type="button" className={s.btn} onClick={submit} disabled={state.kind === 'busy'}>
            {state.kind === 'busy' ? 'Posting…' : 'Post to leaderboard'}
          </button>
        </div>
      </div>
    </div>
  );
}
