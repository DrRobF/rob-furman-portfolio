import Link from 'next/link';
import { notFound } from 'next/navigation';
import s from '../../btf.module.css';
import { pageMeta } from '../../../lib/seo';
import { CATEGORIES, MAX_TOTAL, bandFor, kickerFor, fetchRestaurant } from '../../../../lib/btf';

export const dynamic = 'force-dynamic';

export async function generateMetadata({ params }) {
  let cards = [];
  try {
    cards = await fetchRestaurant(params.key);
  } catch {
    /* fall through to a generic title */
  }
  const name = cards[0]?.restaurant || 'Review';
  return pageMeta({
    title: `${name} | Beyond the Food Review`,
    description: `The full service scorecard for ${name} — ten categories, scored out of ${MAX_TOTAL}.`,
    path: `/beyondthefoodreview/r/${params.key}`,
  });
}

function fmtDate(d) {
  if (!d) return null;
  const [y, m, day] = d.split('-').map(Number);
  return new Date(Date.UTC(y, m - 1, day)).toLocaleDateString('en-US', {
    month: 'long', day: 'numeric', year: 'numeric', timeZone: 'UTC',
  });
}

const avg = (nums) => Math.round(nums.reduce((a, b) => a + b, 0) / nums.length);
const who = (card) => (card.is_host ? 'Rob' : card.scout_name);

// Cards from the same day are one visit. A later return is a new visit, which is
// what makes this page a dashboard rather than a single review.
function groupIntoVisits(cards) {
  const byDate = new Map();
  for (const card of cards) {
    const key = card.visited_on || card.created_at.slice(0, 10);
    if (!byDate.has(key)) byDate.set(key, { date: key, cards: [] });
    byDate.get(key).cards.push(card);
  }
  return [...byDate.values()]
    .map((v) => ({ ...v, score: avg(v.cards.map((c) => c.total)) }))
    .sort((a, b) => b.date.localeCompare(a.date));
}

// The one line that makes the table worth reading: the category they argued
// about most, named before anyone has to scan ten rows to find it.
function splitLede(cards) {
  let top = null;
  for (const cat of CATEGORIES) {
    const vals = cards.map((c) => c[cat.key] || 0);
    const gap = Math.max(...vals) - Math.min(...vals);
    if (!top || gap > top.gap) top = { gap, cat, vals };
  }
  if (!top || top.gap === 0) return 'Same score in all ten categories. No argument to settle.';
  const detail = cards.map((c, i) => `${who(c)} ${top.vals[i]}`).join(', ');
  return `They split hardest on ${top.cat.label} \u2014 ${detail}.`;
}

function VisitComparison({ cards }) {
  return (
    <div className={s.splitTable}>
      <div className={s.splitHead}>
        <span>Category</span>
        {cards.map((c) => <span key={c.id}>{who(c)}</span>)}
        <span>Gap</span>
      </div>
      {CATEGORIES.map((cat) => {
        const vals = cards.map((c) => c[cat.key] || 0);
        const gap = Math.max(...vals) - Math.min(...vals);
        return (
          <div className={s.splitRow} key={cat.key}>
            <span className={s.splitCat}>{cat.label}</span>
            {vals.map((v, i) => <span key={i} className={s.splitVal}>{v}</span>)}
            <span className={gap >= 3 ? s.splitGapBig : s.splitGap}>{gap || '—'}</span>
          </div>
        );
      })}
      <div className={s.splitRow}>
        <span className={s.splitCat}><strong>Total</strong></span>
        {cards.map((c) => <span key={c.id} className={s.splitVal}><strong>{c.total}</strong></span>)}
        <span className={s.splitGap}>
          {Math.max(...cards.map((c) => c.total)) - Math.min(...cards.map((c) => c.total))}
        </span>
      </div>
    </div>
  );
}

// The note that earns the pull quote: newest visit first, and within a visit the
// one with the most to say. A one-word note reads as filler blown up to 22px.
function pickQuote(visits) {
  for (const v of visits) {
    const withNotes = v.cards
      .filter((c) => c.notes && c.notes.trim().length > 12)
      .sort((a, b) => b.notes.trim().length - a.notes.trim().length);
    if (withNotes.length) {
      return { id: withNotes[0].id, text: withNotes[0].notes.trim(), who: who(withNotes[0]), date: v.date };
    }
  }
  return null;
}

export default async function RestaurantPage({ params }) {
  let cards = [];
  try {
    cards = await fetchRestaurant(params.key);
  } catch {
    cards = [];
  }
  if (cards.length === 0) notFound();

  const { restaurant: name, city } = cards[0];
  const visits = groupIntoVisits(cards);
  const standing = avg(visits.map((v) => v.score));
  const latest = visits[0];
  const quote = pickQuote(visits);

  // Averaged once so the ten-line grid and the two callout chips cannot disagree.
  const catAvgs = CATEGORIES.map((c) => ({ ...c, n: avg(cards.map((card) => card[c.key] || 0)) }));
  const best = [...catAvgs].sort((a, b) => b.n - a.n)[0];
  const worst = [...catAvgs].sort((a, b) => a.n - b.n)[0];
  const spread = best.n > worst.n;

  // Everything the old card list repeated now lives at the top of the page. What
  // is left is the disagreement and any note the pull quote did not already use.
  const extraNotes = cards.filter((c) => c.notes && c.id !== (quote && quote.id));
  const anySplit = visits.some((v) => v.cards.length > 1);
  const showCards = anySplit || extraNotes.length > 0 || visits.length > 1;

  return (
    <div className={s.wrap}>
      <div className={s.inner}>
        <Link href="/beyondthefoodreview" className={s.backLink}>← Leaderboard</Link>

        {/* Card on the left stays 460px so one phone screenshot is still a usable
            video graphic. The verdict panel fills the space beside it on desktop. */}
        <div className={s.shotRow}>
        <div className={s.shot}>
          <p className={s.shotSeries}>Beyond the Food Review</p>
          <h1 className={s.shotName}>{name}</h1>
          <p className={s.shotWhere}>{[city, fmtDate(latest.date)].filter(Boolean).join(' · ')}</p>

          <div className={s.shotScore}>
            <span className={s.shotBig}>{standing}</span>
            <span className={s.shotOut}>/ {MAX_TOTAL}</span>
            <span className={s.shotBand}>{bandFor(standing)}</span>
          </div>

          <div className={s.shotGrid}>
            {catAvgs.map((c) => {
              const n = c.n;
              return (
                <div className={s.shotLine} key={c.key}>
                  <span className={s.shotCat}>{c.label}</span>
                  <span className={s.shotBar} aria-hidden="true">
                    {Array.from({ length: 10 }, (_, k) => (
                      <i key={k} className={k < n ? s.shotPipOn : s.shotPip} />
                    ))}
                  </span>
                  <span className={s.shotNum}>{n}</span>
                </div>
              );
            })}
          </div>

          <p className={s.shotFoot}>
            {cards.length === 1
              ? `Scored by ${who(cards[0])}`
              : `${cards.length} cards across ${visits.length} visit${visits.length === 1 ? '' : 's'} · ${
                  cards.map((c) => `${who(c)} ${c.total}`).join(' · ')}`}
          </p>
          <p className={s.shotUrl}>drrobfurman.com/beyondthefoodreview</p>
        </div>

        <aside className={s.verdict}>
          <p className={s.verdictEyebrow}>The verdict</p>
          <p className={s.verdictWord}>{bandFor(standing)}</p>
          <p className={s.verdictKicker}>{kickerFor(standing)}</p>

          {quote ? (
            <blockquote className={s.verdictQuote}>
              <p className={s.verdictQuoteText}>{quote.text}</p>
              <footer className={s.verdictCite}>
                {quote.who} &middot; {fmtDate(quote.date)}
              </footer>
            </blockquote>
          ) : null}

          {spread ? (
            <div className={s.verdictChips}>
              <span className={s.chipGood}>
                {best.n === 10 ? 'Perfect' : 'Strongest'} &middot; {best.label}
                {best.n === 10 ? null : ` (${best.n})`}
              </span>
              <span className={s.chipBad}>Cost them &middot; {worst.label} ({worst.n})</span>
            </div>
          ) : null}
        </aside>
        </div>

        {visits.length > 1 ? (
          <>
            <h2 className={s.h2}>Over time</h2>
            <div className={s.trend}>
              {[...visits].reverse().map((v) => (
                <div className={s.trendCol} key={v.date}>
                  <span className={s.trendNum}>{v.score}</span>
                  <span className={s.trendBarWrap}>
                    <span className={s.trendBar} style={{ height: `${v.score}%` }} />
                  </span>
                  <span className={s.trendDate}>{fmtDate(v.date)?.replace(/, \d{4}$/, '')}</span>
                </div>
              ))}
            </div>
          </>
        ) : null}

        {showCards ? (
          <>
            <h2 className={s.h2}>
              {visits.length > 1 ? 'Every visit' : anySplit ? 'Where they disagreed' : 'From the card'}
            </h2>
            {visits.map((v) => (
              <div className={s.visit} key={v.date}>
                {/* The date and the score only earn their space once there is a
                    second visit to tell this one apart from. */}
                {visits.length > 1 ? (
                  <div className={s.visitHead}>
                    <span className={s.visitDate}>{fmtDate(v.date)}</span>
                    <span className={s.visitScore}>
                      {v.score}<span className={s.scoreOut}>/{MAX_TOTAL}</span>
                    </span>
                  </div>
                ) : null}

                {v.cards.length > 1 ? (
                  <>
                    <p className={s.splitLede}>{splitLede(v.cards)}</p>
                    <VisitComparison cards={v.cards} />
                  </>
                ) : visits.length > 1 ? (
                  <p className={s.visitWho}>
                    {v.cards.map((c) => `${who(c)} ${c.total}`).join('  ·  ')}
                  </p>
                ) : null}

                {v.cards
                  .filter((c) => c.notes && c.id !== (quote && quote.id))
                  .map((c) => (
                    <p className={s.note} key={c.id}>
                      <strong>{who(c)}:</strong> {c.notes}
                    </p>
                  ))}
              </div>
            ))}
          </>
        ) : null}
      </div>
    </div>
  );
}
