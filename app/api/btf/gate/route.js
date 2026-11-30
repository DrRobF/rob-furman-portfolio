import {
  checkPasscode, checkHostPasscode, gateToken, hostToken, GATE_COOKIE, HOST_COOKIE,
} from '../../../../lib/btf';

export async function POST(request) {
  let passcode = '';
  try {
    ({ passcode } = await request.json());
  } catch {
    return Response.json({ ok: false }, { status: 400 });
  }

  if (!checkPasscode(passcode)) {
    return Response.json({ ok: false, error: 'Wrong code.' }, { status: 401 });
  }

  const MAX_AGE = 60 * 60 * 24 * 120;
  const isHost = checkHostPasscode(passcode);
  const res = Response.json({ ok: true, host: isHost });
  res.headers.append(
    'Set-Cookie',
    `${GATE_COOKIE}=${gateToken()}; Path=/; HttpOnly; SameSite=Lax; Secure; Max-Age=${MAX_AGE}`
  );
  if (isHost) {
    res.headers.append(
      'Set-Cookie',
      `${HOST_COOKIE}=${hostToken()}; Path=/; HttpOnly; SameSite=Lax; Secure; Max-Age=${MAX_AGE}`
    );
  }
  return res;
}

export async function DELETE() {
  const res = Response.json({ ok: true });
  for (const name of [GATE_COOKIE, HOST_COOKIE]) {
    res.headers.append('Set-Cookie', `${name}=; Path=/; HttpOnly; SameSite=Lax; Secure; Max-Age=0`);
  }
  return res;
}
