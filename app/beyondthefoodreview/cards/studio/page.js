import { cookies } from 'next/headers';
import Link from 'next/link';
import { redirect } from 'next/navigation';
import { GATE_COOKIE, HOST_COOKIE, gateToken, hostToken, fetchScores, groupByRestaurant } from '../../../../lib/btf';
import s from '../../btf.module.css';
import Studio from './Studio';

export const dynamic = 'force-dynamic';
export const metadata = { title: 'Production Studio | Beyond the Food Review', robots: { index: false, follow: false } };

export default async function StudioPage() {
  const jar = cookies(), gate = gateToken(), host = hostToken();
  if (!gate || !host || jar.get(GATE_COOKIE)?.value !== gate || jar.get(HOST_COOKIE)?.value !== host) {
    redirect('/beyondthefoodreview/cards');
  }
  let groups = [], loadError = false;
  try { groups = groupByRestaurant(await fetchScores()); } catch { loadError = true; }
  return <div className={s.wrap}><div className={s.inner}>
    <Link className={s.backLink} href="/beyondthefoodreview/cards">← Host scorecards</Link>
    <p className={s.eyebrow}>Host only · Beyond the Food Review</p>
    <h1 className={s.h1}>Production Studio</h1>
    <p className={s.lede}>Real evidence. Your voice. No video timeline.</p>
    {loadError && <p role="alert">Could not load the leaderboard. Reload to try again. Original content is still available.</p>}
    <Studio groups={groups} />
  </div></div>;
}
