import { cookies } from 'next/headers';
import Link from 'next/link';
import s from '../btf.module.css';
import { pageMeta } from '../../lib/seo';
import {
  GATE_COOKIE, HOST_COOKIE, fetchRestaurantNames, fetchPending, fetchBoardEntries,
  gateToken, hostToken,
} from '../../../lib/btf';
import { Gate, SignOut } from './Gate';
import { CardSwitch } from './CardSwitch';

export const dynamic = 'force-dynamic';

export const metadata = pageMeta({
  title: 'Scout Cards | Beyond the Food Review',
  description: 'Working scorecards for Beyond the Food Review scouts.',
  path: '/beyondthefoodreview/cards',
  noindex: true,
});

export default async function CardsPage() {
  const token = gateToken();
  const host = hostToken();
  const jar = cookies();
  const authed = Boolean(token) && jar.get(GATE_COOKIE)?.value === token;
  const isHost = authed && Boolean(host) && jar.get(HOST_COOKIE)?.value === host;

  let known = [];
  let pending = [];
  let entries = [];
  if (authed) {
    try {
      known = await fetchRestaurantNames();
    } catch {
      /* suggestions are a convenience, not a requirement */
    }
  }
  if (isHost) {
    try {
      [pending, entries] = await Promise.all([fetchPending(), fetchBoardEntries()]);
    } catch {
      /* an empty queue is better than a broken page */
    }
  }

  return (
    <div className={s.wrap}>
      <div className={s.inner}>
        <p className={s.eyebrow}>Beyond the Food Review</p>
        <h1 className={s.h1}>{authed ? 'Score a restaurant' : 'Scouts only'}</h1>

        {authed ? (
          <>
            <p className={s.lede}>
              Ten categories, ten points each. Put your name in &ldquo;Scored by&rdquo; so the card is credited
              to you — it is remembered on this phone after the first time.{' '}
              {isHost
                ? 'Your cards go on the board as soon as you post them.'
                : 'Post it when you are done and it goes to Rob, who puts it on the board.'}
            </p>
            <div style={{ marginTop: 28 }}>
              <CardSwitch known={known} isHost={isHost} pending={pending} entries={entries} />
            </div>
            <div className={s.gateFoot}>
              {isHost ? null : <Gate variant="host" />}
              <SignOut />
            </div>
          </>
        ) : (
          <>
            <p className={s.lede}>
              These are the working cards. If you were sent a code, use it below. Otherwise the{' '}
              <Link href="/beyondthefoodreview" style={{ color: '#f0b429' }}>
                leaderboard is this way
              </Link>
              .
            </p>
            <Gate />
          </>
        )}
      </div>
    </div>
  );
}
