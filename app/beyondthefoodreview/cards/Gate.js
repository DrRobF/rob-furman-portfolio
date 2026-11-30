'use client';

import { useState } from 'react';
import s from '../btf.module.css';

// Two jobs, one form. "scout" is the front door for anyone not signed in.
// "host" is for someone already signed in as a scout who needs to upgrade:
// the host code sets the extra cookie that shows the approval queue. Without
// it, a scout cookie from a previous visit means the front door never appears
// again and there is nowhere to type the host code.
export function Gate({ variant = 'scout' }) {
  const host = variant === 'host';
  const [open, setOpen] = useState(!host);
  const [passcode, setPasscode] = useState('');
  const [error, setError] = useState('');
  const [busy, setBusy] = useState(false);

  async function submit(e) {
    e.preventDefault();
    setBusy(true);
    setError('');
    try {
      const res = await fetch('/api/btf/gate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ passcode }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) {
        setError(data.error || 'Wrong code.');
      } else if (host && !data.host) {
        // The scout code is accepted at this field too, which would look like
        // success and change nothing. Say so plainly.
        setError('That is the scout code. The host code is a different one.');
      } else {
        window.location.reload();
        return;
      }
    } catch {
      setError('Something went wrong. Try again.');
    }
    setBusy(false);
  }

  if (host && !open) {
    return (
      <p className={s.note}>
        <button type="button" className={s.suggestBtn} onClick={() => setOpen(true)}>
          Host sign-in
        </button>
      </p>
    );
  }

  return (
    <form className={s.gate} onSubmit={submit}>
      <label className={s.label} htmlFor={host ? 'btf-host-pass' : 'btf-pass'}>
        {host ? 'Host code' : 'Scout code'}
      </label>
      <input
        id={host ? 'btf-host-pass' : 'btf-pass'}
        className={s.input}
        type="password"
        autoComplete="off"
        value={passcode}
        onChange={(e) => setPasscode(e.target.value)}
        placeholder="Enter the code"
      />
      <button className={s.btn} type="submit" disabled={busy}>
        {busy ? 'Checking…' : host ? 'Unlock approvals' : 'Open the cards'}
      </button>
      {error ? <p className={s.err}>{error}</p> : null}
    </form>
  );
}

// So nobody is ever stuck signed in as the wrong thing again.
export function SignOut() {
  const [busy, setBusy] = useState(false);

  async function out() {
    setBusy(true);
    try {
      await fetch('/api/btf/gate', { method: 'DELETE' });
      window.location.reload();
    } catch {
      setBusy(false);
    }
  }

  return (
    <button type="button" className={s.suggestBtn} onClick={out} disabled={busy}>
      {busy ? 'Signing out…' : 'Sign out'}
    </button>
  );
}
