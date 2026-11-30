import { cookies } from 'next/headers';
import {
  GATE_COOKIE, HOST_COOKIE, gateToken, hostToken, approveScore, dismissScore,
} from '../../../../lib/btf';
import { tidyCity } from '../../../../lib/city';

// Host only. A scout can post a card; only the host decides it is real and
// which restaurant it belongs to.
export async function POST(request) {
  const token = gateToken();
  const host = hostToken();
  const jar = cookies();
  const signedIn = Boolean(token) && jar.get(GATE_COOKIE)?.value === token;
  const isHost = Boolean(host) && jar.get(HOST_COOKIE)?.value === host;

  if (!signedIn || !isHost) {
    return Response.json({ ok: false, error: 'Host only.' }, { status: 401 });
  }

  let body;
  try {
    body = await request.json();
  } catch {
    return Response.json({ ok: false, error: 'Bad request.' }, { status: 400 });
  }

  const id = String(body.id || '').trim();
  if (!/^[0-9a-f-]{36}$/i.test(id)) {
    return Response.json({ ok: false, error: 'Which card?' }, { status: 400 });
  }

  // Removal sets a flag; the row stays on disk.
  if (body.action === 'remove') {
    try {
      const row = await dismissScore(id);
      if (!row) return Response.json({ ok: false, error: 'Card not found.' }, { status: 404 });
      return Response.json({ ok: true, row, removed: true });
    } catch (err) {
      console.error('[btf] remove failed', err);
      return Response.json({ ok: false, error: 'Could not remove. Try again.' }, { status: 500 });
    }
  }

  // No target means "approve it as it stands" — the solo review.
  const restaurant = String(body.restaurant || '').trim().slice(0, 120);
  const target = restaurant
    ? { restaurant, city: tidyCity(String(body.city || '').slice(0, 80)) || null }
    : null;

  try {
    const row = await approveScore(id, target);
    if (!row) return Response.json({ ok: false, error: 'Card not found.' }, { status: 404 });
    return Response.json({ ok: true, row });
  } catch (err) {
    console.error('[btf] approve failed', err);
    return Response.json({ ok: false, error: 'Could not approve. Try again.' }, { status: 500 });
  }
}
