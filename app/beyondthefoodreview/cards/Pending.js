'use client';

import { useState } from 'react';
import { useRouter } from 'next/navigation';
import s from '../btf.module.css';
import { CATEGORIES, MAX_TOTAL } from '../../../lib/btf-shared';

// The queue. A scout's card lands here; the host says whether it is real and
// which restaurant it belongs to. Choosing an entry copies that entry's name
// and city onto the card, and the generated key does the merging.
export function Pending({ cards = [], entries = [] }) {
  const [rows, setRows] = useState(cards);
  const [picked, setPicked] = useState({});
  const [busy, setBusy] = useState(null);
  const [confirming, setConfirming] = useState(null);
  const [err, setErr] = useState('');
  const router = useRouter();

  async function send(card, payload, failure) {
    setErr('');
    setBusy(card.id);
    try {
      const res = await fetch('/api/btf/approve', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id: card.id, ...payload }),
      });
      const data = await res.json().catch(() => ({}));
      if (res.ok && data.ok) {
        setRows((prev) => prev.filter((r) => r.id !== card.id));
        // The board, the tab count and the approval targets all just changed.
        router.refresh();
      } else {
        setErr(data.error || failure);
      }
    } catch {
      setErr('Could not reach the server.');
    } finally {
      setBusy(null);
    }
  }

  function approve(card) {
    const choice = picked[card.id] ?? '';
    const target = choice === '' ? null : entries[Number(choice)];
    return send(
      card,
      target ? { restaurant: target.restaurant, city: target.city } : {},
      'Could not approve that one.'
    );
  }

  // Two taps, because this is the one button on the page that takes a card
  // away. It is a flag, not a delete, so a mis-tap is recoverable.
  function remove(card) {
    if (confirming !== card.id) {
      setConfirming(card.id);
      return undefined;
    }
    setConfirming(null);
    return send(card, { action: 'remove' }, 'Could not remove that one.');
  }

  if (rows.length === 0) {
    return <p className={s.note}>Nothing waiting. Scout cards land here before they hit the board.</p>;
  }

  return (
    <div>
      {err ? <div className={s.statusErr} role="status">{err}</div> : null}

      {rows.map((card) => (
        <div className={s.catBlock} key={card.id}>
          <div className={s.catHead}>
            <span className={s.catTitle}>{card.restaurant}</span>
            <span className={s.pendingScore}>{card.total}/{MAX_TOTAL}</span>
          </div>
          <p className={s.catBlurb}>
            {card.scout_name}
            {card.city ? ` · ${card.city}` : ' · no city given'}
            {card.visited_on ? ` · visited ${card.visited_on}` : ''}
          </p>

          <div className={s.pendingScores}>
            {CATEGORIES.map((c) => (
              <span key={c.key} className={s.pendingPip}>
                {c.label} <strong>{card[c.key] ?? '—'}</strong>
              </span>
            ))}
          </div>

          {card.notes ? <p className={s.pendingNotes}>{card.notes}</p> : null}

          <label className={s.label} htmlFor={`target-${card.id}`} style={{ marginTop: 14 }}>
            Goes with
          </label>
          <select
            id={`target-${card.id}`}
            className={s.input}
            value={picked[card.id] ?? ''}
            onChange={(e) => setPicked((p) => ({ ...p, [card.id]: e.target.value }))}
          >
            <option value="">Its own entry — {card.restaurant}</option>
            {entries.map((e, i) => (
              <option key={e.label} value={String(i)}>{e.label}</option>
            ))}
          </select>
          <p className={s.matchHint}>
            {picked[card.id]
              ? 'The card takes that entry’s name and city, and joins it on the board.'
              : 'Posts as typed, as a restaurant of its own.'}
          </p>

          <div className={s.pendingActions}>
            <button
              type="button"
              className={s.btn}
              disabled={busy === card.id}
              onClick={() => approve(card)}
            >
              {busy === card.id ? 'Working…' : 'Approve'}
            </button>
            <button
              type="button"
              className={`${s.btn} ${s.btnGhost}`}
              disabled={busy === card.id}
              onClick={() => remove(card)}
            >
              {confirming === card.id ? 'Tap again to remove' : 'Remove'}
            </button>
          </div>
          {confirming === card.id ? (
            <p className={s.matchHint}>
              It comes off the queue and the board. Nothing is destroyed — ask Claude and it comes back.{' '}
              <button type="button" className={s.suggestBtn} onClick={() => setConfirming(null)}>
                Cancel
              </button>
            </p>
          ) : null}
        </div>
      ))}
    </div>
  );
}
