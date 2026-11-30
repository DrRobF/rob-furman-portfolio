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
  const [err, setErr] = useState('');
  const router = useRouter();

  async function approve(card) {
    setErr('');
    setBusy(card.id);
    const choice = picked[card.id] ?? '';
    const target = choice === '' ? null : entries[Number(choice)];
    try {
      const res = await fetch('/api/btf/approve', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          id: card.id,
          ...(target ? { restaurant: target.restaurant, city: target.city } : {}),
        }),
      });
      const data = await res.json().catch(() => ({}));
      if (res.ok && data.ok) {
        setRows((prev) => prev.filter((r) => r.id !== card.id));
        // The board, the tab count and the approval targets all just changed.
        router.refresh();
      } else {
        setErr(data.error || 'Could not approve that one.');
      }
    } catch {
      setErr('Could not reach the server.');
    } finally {
      setBusy(null);
    }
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

          <button
            type="button"
            className={s.btn}
            style={{ marginTop: 12 }}
            disabled={busy === card.id}
            onClick={() => approve(card)}
          >
            {busy === card.id ? 'Approving…' : 'Approve'}
          </button>
        </div>
      ))}
    </div>
  );
}
