"""Builds docs/verified.html and docs/reset.html. Run with the project URL and anon key:
python3 tools/make-auth-pages.py https://xxxx.supabase.co ANON_KEY"""
import sys
url = sys.argv[1] if len(sys.argv) > 1 else "__SUPABASE_URL__"
anon = sys.argv[2] if len(sys.argv) > 2 else "__SUPABASE_ANON_KEY__"

HEAD = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>TITLE</title><link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:image" content="https://simo.marrin.app/og-image.png"><meta name="robots" content="noindex">
<style>
:root{--clay:#D97757;--bg:#141413;--card:#201F1D;--line:#2E2C29;--ink:#FAF9F5;--muted:#A8A59C}
*{box-sizing:border-box}body{margin:0;min-height:100vh;display:grid;place-items:center;background:var(--bg);color:var(--ink);font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;padding:20px}
.card{width:100%;max-width:420px;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:32px 28px;text-align:center}
img{width:72px;height:72px;border-radius:16px}h1{font-size:24px;margin:16px 0 6px}p{color:var(--muted);margin:0 0 18px}
input{width:100%;padding:12px 14px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--ink);font:inherit;margin-bottom:10px}
input:focus{outline:none;border-color:var(--clay)}button{width:100%;padding:12px;border:0;border-radius:10px;background:var(--clay);color:#141413;font:600 16px system-ui;cursor:pointer}
button:disabled{opacity:.5}.msg{min-height:22px;margin-top:12px;color:var(--muted);font-size:14px}.err{color:#E5787A}
</style></head><body><main class="card"><img src="/icon-192.png" alt="SIMO">"""

VERIFIED = HEAD.replace("TITLE", "SIMO — Email confirmed") + """
<h1 id="t">Email confirmed</h1><p id="d">Your SIMO account is ready. Go back to the SIMO app and sign in.</p>
</main><script>
const q = new URLSearchParams(location.hash.slice(1) + '&' + location.search.slice(1));
if (q.get('error')) {
  document.getElementById('t').textContent = "This link didn't work";
  document.getElementById('d').textContent = (q.get('error_description') || 'The link may have expired.').replace(/\\+/g, ' ') +
    ' Open SIMO and sign in. If needed, SIMO can send the confirmation email again.';
}
history.replaceState(null, '', location.pathname);
</script></body></html>
"""

RESET = HEAD.replace("TITLE", "SIMO — New password") + """
<h1>Choose a new password</h1><p>For your SIMO account.</p>
<form id="f"><input id="p1" type="password" placeholder="New password (at least 8 characters)" autocomplete="new-password" required minlength="8">
<input id="p2" type="password" placeholder="Repeat the new password" autocomplete="new-password" required minlength="8">
<button id="b">Save password</button></form><div id="m" class="msg"></div>
</main><script>
const SUPABASE_URL = "URL_HERE", ANON_KEY = "ANON_HERE";
const q = new URLSearchParams(location.hash.slice(1));
const token = q.get('access_token');
history.replaceState(null, '', location.pathname);
const m = document.getElementById('m'), f = document.getElementById('f'), b = document.getElementById('b');
function say(t, bad) { m.textContent = t; m.className = 'msg' + (bad ? ' err' : ''); }
if (!token) {
  f.style.display = 'none';
  say(q.get('error_description') ? q.get('error_description').replace(/\\+/g, ' ') : 'This link is missing or has expired. In SIMO, click “Forgot password?” again.', true);
}
f.addEventListener('submit', async e => {
  e.preventDefault();
  const a = document.getElementById('p1').value, a2 = document.getElementById('p2').value;
  if (a !== a2) return say('The two passwords are different.', true);
  b.disabled = true; say('Saving…');
  try {
    const r = await fetch(SUPABASE_URL + '/auth/v1/user', { method: 'PUT',
      headers: { 'apikey': ANON_KEY, 'Authorization': 'Bearer ' + token, 'Content-Type': 'application/json' },
      body: JSON.stringify({ password: a }) });
    const j = await r.json().catch(() => ({}));
    if (!r.ok) { b.disabled = false; return say(j.msg || j.error_description || "Couldn't save. The link may have expired.", true); }
    f.style.display = 'none';
    say('Done. Go back to SIMO and sign in with your new password.');
  } catch (err) { b.disabled = false; say("Couldn't reach SIMO. Check your connection.", true); }
});
</script></body></html>
""".replace("URL_HERE", url).replace("ANON_HERE", anon)

open("docs/verified.html", "w").write(VERIFIED)
open("docs/reset.html", "w").write(RESET)
print("ok")

import os
os.makedirs("docs/admin", exist_ok=True)
tpl = open("tools/admin.template.html").read()
open("docs/admin/index.html", "w").write(tpl.replace("__SUPABASE_URL__", url).replace("__SUPABASE_ANON_KEY__", anon))
print("admin ok")
