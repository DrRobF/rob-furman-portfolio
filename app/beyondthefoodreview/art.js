// Original line art for Beyond the Food Review. Drawn here rather than
// sourced, so there is nothing to license and nothing to break if a CDN
// moves. Everything inherits currentColor and scales with its container.

const base = {
  viewBox: '0 0 24 24',
  fill: 'none',
  stroke: 'currentColor',
  strokeWidth: 1.6,
  strokeLinecap: 'round',
  strokeLinejoin: 'round',
  'aria-hidden': true,
};

function Shaker(p) {
  return (
    <svg {...base} {...p}>
      <path d="M8.5 9h7l1 11.5a1 1 0 0 1-1 1.1H8.5a1 1 0 0 1-1-1.1L8.5 9Z" />
      <path d="M9 9V6a3 3 0 0 1 6 0v3" />
      <path d="M10.5 4.2h3" />
      <circle cx="10.6" cy="12.4" r=".45" fill="currentColor" stroke="none" />
      <circle cx="13.4" cy="12.4" r=".45" fill="currentColor" stroke="none" />
      <circle cx="12" cy="14.6" r=".45" fill="currentColor" stroke="none" />
    </svg>
  );
}

function Table(p) {
  return (
    <svg {...base} {...p}>
      <path d="M3 10.5h18" />
      <path d="M5.5 10.5 4 20" />
      <path d="M18.5 10.5 20 20" />
      <path d="M5 7.5h14l2 3H3l2-3Z" />
      <circle cx="9" cy="5" r=".5" fill="currentColor" stroke="none" />
      <circle cx="13.5" cy="4" r=".5" fill="currentColor" stroke="none" />
      <circle cx="16" cy="5.6" r=".5" fill="currentColor" stroke="none" />
    </svg>
  );
}

function Napkin(p) {
  return (
    <svg {...base} {...p}>
      <path d="M4 5.5h16v13H4z" />
      <path d="M4 5.5 20 18.5" />
      <path d="M12 5.5v13" />
    </svg>
  );
}

function Greeting(p) {
  return (
    <svg {...base} {...p}>
      <path d="M4 20V5a1 1 0 0 1 1-1h7v16" />
      <path d="M3 20h10" />
      <circle cx="9.7" cy="12" r=".6" fill="currentColor" stroke="none" />
      <path d="M15.5 6.5h5.5v5h-2l-1.6 2v-2h-1.9z" />
    </svg>
  );
}

function Clock(p) {
  return (
    <svg {...base} {...p}>
      <circle cx="12" cy="12.5" r="7.5" />
      <path d="M12 8.5v4l2.8 1.8" />
      <path d="M9.5 3.2h5" />
    </svg>
  );
}

function Plate(p) {
  return (
    <svg {...base} {...p}>
      <path d="M3.5 17.5h17" />
      <path d="M5.5 17.5a6.5 6.5 0 0 1 13 0" />
      <path d="M12 11V8.5" />
      <circle cx="12" cy="7.3" r="1" />
    </svg>
  );
}

function Glass(p) {
  return (
    <svg {...base} {...p}>
      <path d="M7.5 4h9l-1.2 16.2a1 1 0 0 1-1 .9h-4.6a1 1 0 0 1-1-.9L7.5 4Z" />
      <path d="M8.3 13.2h7.4" />
    </svg>
  );
}

function Menu(p) {
  return (
    <svg {...base} {...p}>
      <path d="M12 6.2C10.4 5 8.2 4.5 5 4.5v14c3.2 0 5.4.5 7 1.7 1.6-1.2 3.8-1.7 7-1.7v-14c-3.2 0-5.4.5-7 1.7Z" />
      <path d="M12 6.2V20" />
      <path d="M7.6 9h2.2M7.6 12h2.2M14.2 9h2.2M14.2 12h2.2" />
    </svg>
  );
}

function Door(p) {
  return (
    <svg {...base} {...p}>
      <path d="M6 20V5a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v15" />
      <path d="M4.5 20h15" />
      <circle cx="15" cy="12.5" r=".7" fill="currentColor" stroke="none" />
      <path d="M9.4 7.5h5.2" />
    </svg>
  );
}

function Receipt(p) {
  return (
    <svg {...base} {...p}>
      <path d="M6 3.5h12v17l-2-1.3-2 1.3-2-1.3-2 1.3-2-1.3-2 1.3z" />
      <path d="M9 8h6M9 11.5h6M9 15h3.5" />
    </svg>
  );
}

// Keyed to CATEGORIES in lib/btf-shared.js.
export const CATEGORY_ART = {
  shaker: Shaker,
  table_condition: Table,
  napkin: Napkin,
  greeting: Greeting,
  order_wait: Clock,
  food_wait: Plate,
  water: Glass,
  menu: Menu,
  bathroom: Door,
  check_exit: Receipt,
};

// The hero: an oversized shaker mid-pour, with the grains falling. Sits
// behind the headline at low opacity, so it reads as texture, not clipart.
export function HeroShaker({ className }) {
  return (
    <svg
      className={className}
      viewBox="0 0 320 420"
      fill="none"
      stroke="currentColor"
      strokeWidth="2"
      strokeLinecap="round"
      aria-hidden="true"
    >
      <g transform="rotate(24 160 150)">
        <path d="M112 112h96l12 150a14 14 0 0 1-14 15h-92a14 14 0 0 1-14-15l12-150Z" />
        <path d="M121 112V72a39 39 0 0 1 78 0v40Z" />
        <path d="M137 60h46" />
        <path d="M112 150h96" />
        <circle cx="146" cy="186" r="4" fill="currentColor" stroke="none" />
        <circle cx="174" cy="186" r="4" fill="currentColor" stroke="none" />
        <circle cx="160" cy="214" r="4" fill="currentColor" stroke="none" />
        <circle cx="146" cy="242" r="4" fill="currentColor" stroke="none" />
        <circle cx="174" cy="242" r="4" fill="currentColor" stroke="none" />
      </g>
      {/* the pour */}
      <circle cx="214" cy="300" r="3" fill="currentColor" stroke="none" />
      <circle cx="228" cy="330" r="2.4" fill="currentColor" stroke="none" />
      <circle cx="238" cy="356" r="3.2" fill="currentColor" stroke="none" />
      <circle cx="248" cy="382" r="2.2" fill="currentColor" stroke="none" />
      <circle cx="222" cy="372" r="2.6" fill="currentColor" stroke="none" />
      <circle cx="258" cy="404" r="2.8" fill="currentColor" stroke="none" />
    </svg>
  );
}
