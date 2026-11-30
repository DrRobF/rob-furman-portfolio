import Link from 'next/link';
import s from './btf.module.css';
import { pageMeta } from '../lib/seo';
import { CATEGORIES, MAX_TOTAL, bandFor, fetchScores, groupByRestaurant } from '../../lib/btf';
import { CATEGORY_ART, HeroShaker } from './art';

export const dynamic = 'force-dynamic';

export const metadata = pageMeta({
  title: 'Beyond the Food Review | Dr. Rob Furman',
  description:
    'A restaurant review series that ignores the food. Ten categories of service and upkeep, scored out of 100, from the salt shaker to the check. See the running leaderboard.',
  path: '/beyondthefoodreview',
});

// Drop a photo at public/images/btf/hero.jpg and put its path here, and it
// becomes the hero backdrop behind the headline. One of the shaker-to-the-light
// shots works better than anything stock: it is the actual brand, and nobody
// else has it. Leave it null and the drawn shaker carries the hero instead.
const HERO_PHOTO = '/images/btf/hero.jpg';

// Photos shown at the top of a category tile. A category with no entry here
// just shows its icon, so add one whenever a good shot turns up.
const CATEGORY_PHOTO = {
  shaker: ['/images/btf/cat-shaker.jpg', 'Salt scattered on a blue placemat after one tip of the shaker'],
  table_condition: ['/images/btf/cat-table.jpg', 'A glossy wood tabletop catching the light'],
  napkin: ['/images/btf/cat-napkin.jpg', 'A napkin dispenser beside the ketchup and sugar caddy'],
  water: ['/images/btf/cat-water.jpg', 'A water glass drunk down to the dregs with nobody coming to refill it'],
  menu: ['/images/btf/cat-menu.jpg', 'A laminated menu with glare across it'],
};

// Field evidence: shots that do not belong to one category but earn their spot.
const EVIDENCE = [
  ['/images/btf/ex-uv.jpg', 'Grains on a scratched tabletop, caught in blue light', 'Exhibit B'],
  ['/images/btf/ex-plate.jpg', 'A chipped corner on a white plate. The rice is not the story.', 'Exhibit C'],
  ['/images/btf/ex-creamers.jpg', 'A condiment caddy and a bowl of creamers, ready or not', 'Exhibit D'],
  ['/images/btf/ex-window.jpg', 'One shaker, one view of the tarmac', 'Exhibit E'],
];

const SCALE = [
  [10, '9 – 10', 'Somebody is genuinely paying attention.'],
  [8, '7 – 8', 'Well run. A small thing slipped.'],
  [6, '5 – 6', 'Nobody checked today.'],
  [4, '3 – 4', 'Nobody has checked in a while.'],
  [2, '1 – 2', 'This is a choice they are making.'],
];

function Stat({ figure, label }) {
  return (
    <div className={s.stat}>
      <span className={s.statFig}>{figure}</span>
      <span className={s.statLab}>{label}</span>
    </div>
  );
}

// One bar, one length, no colour coding: the number and the words carry the
// verdict, so the board reads the same for anyone who cannot separate red
// from green.
function ScoreBar({ value }) {
  return (
    <span className={s.barTrack} aria-hidden="true">
      <span className={s.barFill} style={{ width: `${Math.max(3, value)}%` }} />
    </span>
  );
}

function subtitle(g) {
  const who = g.cards.length === 1
    ? (g.cards[0].is_host ? 'Reviewed by Rob' : `Scout: ${g.cards[0].scout_name}`)
    : `${g.cards.length} reviews${g.spread >= 10 ? ` · they disagreed by ${g.spread}` : ''}`;
  return [g.city, who].filter(Boolean).join(' · ');
}

export default async function BeyondTheFoodReviewPage() {
  let groups = [];
  let unavailable = false;
  try {
    groups = groupByRestaurant(await fetchScores());
  } catch {
    unavailable = true;
  }

  const [champion, ...rest] = groups;
  const cardCount = groups.reduce((n, g) => n + g.cards.length, 0);
  const cityCount = new Set(groups.map((g) => g.city).filter(Boolean)).size;

  return (
    <div className={s.wrap}>
      <section className={s.hero}>
        <div className={s.inner}>
          <div className={s.heroGrid}>
            <div>
              <p className={s.eyebrow}>Beyond the Food Review</p>
              <h1 className={s.h1}>
                Nobody reviews<br />the salt shaker.
              </h1>
              <p className={s.lede}>
                Everybody reviews the food. We review everything else: whether the shaker pours,
                whether the table was wiped, how long you sat before a human said hello.{' '}
                <strong>Ten categories, ten points each, one hundred possible.</strong> Nothing about
                anybody&apos;s cooking — just whether the place is paying attention.
              </p>

              {groups.length > 0 ? (
                <div className={s.stats}>
                  <Stat figure={groups.length} label={groups.length === 1 ? 'Restaurant scored' : 'Restaurants scored'} />
                  <Stat figure={cardCount} label={cardCount === 1 ? 'Card filed' : 'Cards filed'} />
                  <Stat figure={`${champion.average}`} label="Top score" />
                  {cityCount > 1 ? <Stat figure={cityCount} label="Cities" /> : null}
                </div>
              ) : null}
            </div>

            {HERO_PHOTO ? (
              <div className={s.heroPhotoWrap}>
                <div className={s.heroPhoto} style={{ backgroundImage: `url(${HERO_PHOTO})` }} role="img"
                  aria-label="A salt shaker held up to the light in a blue-lit bar." />
                <span className={s.heroStamp}>Exhibit A</span>
              </div>
            ) : (
              <HeroShaker className={s.heroArt} />
            )}
          </div>
        </div>
      </section>

      <div className={s.inner}>
        <h2 className={s.h2}>The leaderboard</h2>

        {groups.length === 0 ? (
          <div className={s.board}>
            <p className={s.empty}>
              {unavailable
                ? 'The leaderboard is taking a breather. Check back shortly.'
                : 'First reviews are being scored now. Check back shortly.'}
            </p>
          </div>
        ) : (
          <>
            <Link className={s.champ} href={`/beyondthefoodreview/r/${champion.key}`}>
              <span className={s.champTag}>Leading the board</span>
              <span className={s.champBody}>
                <span className={s.champName}>{champion.restaurant}</span>
                <span className={s.champMeta}>{subtitle(champion)}</span>
                <span className={s.champBand}>{bandFor(champion.average)}</span>
              </span>
              <span className={s.champScore}>
                <span className={s.champNum}>{champion.average}</span>
                <span className={s.champOut}>out of {MAX_TOTAL}</span>
              </span>
              <ScoreBar value={champion.average} />
            </Link>

            {rest.length > 0 ? (
              <div className={s.board}>
                {rest.map((g, i) => (
                  <Link className={s.row} key={g.key} href={`/beyondthefoodreview/r/${g.key}`}>
                    <span className={s.rank}>{i + 2}</span>
                    <span className={s.rowMain}>
                      <span className={s.name}>{g.restaurant}</span>
                      <span className={s.meta}>{subtitle(g)}</span>
                      <ScoreBar value={g.average} />
                    </span>
                    <span className={s.rowRight}>
                      <span className={s.score}>
                        {g.average}
                        <span className={s.scoreOut}>/{MAX_TOTAL}</span>
                      </span>
                      <span className={s.band}>{bandFor(g.average)}</span>
                    </span>
                  </Link>
                ))}
              </div>
            ) : null}
          </>
        )}

        <h2 className={s.h2}>Field evidence</h2>
        <div className={s.evidence}>
          {EVIDENCE.map(([src, caption, tag]) => (
            <figure className={s.exhibit} key={src}>
              <div className={s.exhibitPhoto} style={{ backgroundImage: `url(${src})` }} role="img" aria-label={caption} />
              <figcaption className={s.exhibitCap}>
                <span className={s.exhibitTag}>{tag}</span>
                {caption}
              </figcaption>
            </figure>
          ))}
        </div>

        <h2 className={s.h2}>What gets scored</h2>
        <div className={s.cats}>
          {CATEGORIES.map((c, i) => {
            const Art = CATEGORY_ART[c.key];
            const photo = CATEGORY_PHOTO[c.key];
            return (
              <div className={s.cat} key={c.key}>
                {photo ? (
                  <div className={s.catPhoto} style={{ backgroundImage: `url(${photo[0]})` }} role="img" aria-label={photo[1]} />
                ) : null}
                <span className={s.catIcon}>{Art ? <Art width="24" height="24" /> : null}</span>
                <span className={s.catNum}>{String(i + 1).padStart(2, '0')}</span>
                <p className={s.catName}>{c.label}</p>
                <p className={s.catBlurb}>{c.blurb}</p>
              </div>
            );
          })}
        </div>

        <h2 className={s.h2}>How the ten points work</h2>
        <div className={s.scale}>
          {SCALE.map(([pips, n, what]) => (
            <div className={s.scaleRow} key={n}>
              <span className={s.scaleNum}>{n}</span>
              <span className={s.scalePips} aria-hidden="true">
                {Array.from({ length: 10 }, (_, k) => (
                  <span key={k} className={k < pips ? s.pipFull : s.pipEmpty} />
                ))}
              </span>
              <span className={s.scaleWhat}>{what}</span>
            </div>
          ))}
        </div>
        <p className={s.note}>
          Every category is something you can see from your own seat, which means you can argue with the
          score but not with the evidence. Food is subjective. A crusted shaker is not.
        </p>

        <div className={s.cta}>
          <h2 className={s.ctaH}>Scoring somewhere yourself?</h2>
          <p className={s.ctaP}>
            Scouts in other cities keep this board honest. If you have the code, the cards are waiting.
          </p>
          <Link className={s.ctaBtn} href="/beyondthefoodreview/cards">
            Open the scorecard
          </Link>
        </div>
      </div>
    </div>
  );
}
