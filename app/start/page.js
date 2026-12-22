import { pageMeta } from '../lib/seo';

export const metadata = pageMeta({
  title: 'Free Resources for Band Directors & School Leaders | Dr. Rob Furman',
  description:
    'Pick your lane: free guides and resources for band and music teachers, or for principals and school leaders. From Dr. Rob Furman, principal and former high school band director.',
  path: '/start',
});

// Link-in-bio destination for TikTok and Instagram. Two audiences arrive here from
// very different posts (band stories, school leadership scenarios), so the page
// sorts them before it asks for anything.
const LANES = [
  {
    id: 'band',
    tone: 'gold',
    heading: 'Band & Music Teachers',
    who: 'Band directors, music teachers, and anyone who survived marching season.',
    offers: [
      {
        tag: 'Free',
        title: '5 Lessons Every Teacher Can Steal From the Band Director',
        blurb:
          'The things a rehearsal room teaches you that no education class ever will. Four pages, written up properly.',
        href: 'https://drrobfurman.gumroad.com/l/qzkozh',
        cta: 'Download free',
        primary: true,
      },
      {
        tag: 'Course · $79',
        title: 'Write, Record, Release',
        blurb:
          'A full middle-school songwriting and recording unit built on the IB/MYP framework. Your students write it, record it, and put it out.',
        href: 'https://drrobfurman.gumroad.com/l/evirg',
        cta: 'Get the course',
      },
    ],
  },
  {
    id: 'leaders',
    tone: 'blue',
    heading: 'Principals & School Leaders',
    who: 'Principals, APs, deans, and teachers eyeing the chair.',
    offers: [
      {
        tag: 'Free',
        title: 'Challenge My Arguments — Prompts for Students',
        blurb:
          'Prompts that push students to argue back at the AI instead of taking the first answer it gives them.',
        href: 'https://drrobfurman.gumroad.com/l/Challengeprompts',
        cta: 'Download free',
        primary: true,
      },
      {
        tag: 'Deck · $19',
        title: 'What Would You Do? 12 School Leadership Scenarios',
        blurb:
          'Twelve real calls I had to make, and what I actually chose. The ones from TikTok — all twelve, with the reasoning.',
        href: 'https://drrobfurman.gumroad.com/l/wdenp',
        cta: 'Get the deck',
      },
      {
        tag: 'Free · No signup',
        title: 'H.E.L.P. simulations',
        blurb:
          'Practice a hard parent call, or walk one student\u2019s entire school day. Built for staff meetings and PD.',
        href: '/human-equation-suite',
        cta: 'Try them',
      },
    ],
  },
];

const MORE = [
  { href: '/resources', label: 'All kits & resources' },
  { href: 'https://www.askvic.ai/', label: 'VIC — free lesson planner for teachers', external: true },
  { href: '/articles', label: 'Articles & writing' },
  { href: '/contact', label: 'Speaking & workshops' },
];

export default function StartPage() {
  return (
    <section className="section section-light">
      <div className="container narrow">
        <div className="start-intro">
          <h1>Free resources for teachers and school leaders</h1>
          <p className="lead">
            Principal. Former high school band director. Thirty years in schools, twenty of them as
            an administrator. Pick the side you&rsquo;re on and I&rsquo;ll point you at the right
            free thing.
          </p>
        </div>

        {LANES.map((lane) => (
          <div key={lane.id} className={`card start-lane start-lane-${lane.tone} top-space-sm`}>
            <h2 className="start-lane-heading">{lane.heading}</h2>
            <p className="start-lane-who">{lane.who}</p>

            {lane.offers.map((offer) => {
              const external = offer.href.startsWith('http');
              return (
                <div key={offer.title} className="start-offer">
                  <span className="start-tag">{offer.tag}</span>
                  <h3 className="start-offer-title">{offer.title}</h3>
                  <p className="start-offer-blurb">{offer.blurb}</p>
                  <a
                    className={`button ${offer.primary ? 'primary' : 'secondary'}`}
                    href={offer.href}
                    {...(external ? { target: '_blank', rel: 'noreferrer' } : {})}
                  >
                    {offer.cta}
                  </a>
                </div>
              );
            })}
          </div>
        ))}

        <div className="start-more top-space-sm">
          <h2 className="start-more-heading">Everything else</h2>
          <ul className="start-more-list">
            {MORE.map((item) => (
              <li key={item.href}>
                <a
                  className="text-link"
                  href={item.href}
                  {...(item.external ? { target: '_blank', rel: 'noreferrer' } : {})}
                >
                  {item.label} &rarr;
                </a>
              </li>
            ))}
          </ul>
        </div>
      </div>
    </section>
  );
}
