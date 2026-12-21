# -*- coding: utf-8 -*-
from core import NAME, BASE

def admin_page():
    logo = '<img src="../brand/logo-h-dark.svg" alt="D.Will Marine LLC" width="220" height="86">'
    lock_logo = '<img src="../brand/logo-h-light.svg" alt="D.Will Marine LLC" width="220" height="86">'
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Photo manager | {NAME}</title>
<meta name="robots" content="noindex, nofollow">
<meta name="description" content="Private photo manager for the D.Will Marine website.">
<link rel="canonical" href="{BASE}admin/">
<link rel="icon" href="../brand/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=DM+Mono:wght@400;500&family=Figtree:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="admin.css">
<script>
if (/\\/admin$/.test(location.pathname)) location.replace(location.pathname + '/' + location.search + location.hash);
try {{ if (sessionStorage.getItem('dwill-admin-unlocked') === '1') document.documentElement.classList.add('admin-unlocked'); }} catch (e) {{}}
</script>
</head>
<body class="admin admin-locked">
<div class="admin-lock" id="admin-lock">
<div class="admin-lock-card">
{lock_logo}
<p class="admin-kicker">D.Will Marine client portal</p>
<h1>Photo manager</h1>
<p class="admin-lock-lead">Enter the admin password to view and edit website photos.</p>
<form id="admin-lock-form" class="admin-lock-form" autocomplete="on">
<label class="admin-lock-label" for="admin-password">Password</label>
<div class="admin-lock-row">
<input id="admin-password" name="password" type="password" autocomplete="current-password" autofocus spellcheck="false">
<button class="btn ghost" type="button" id="admin-password-toggle" aria-pressed="false" aria-controls="admin-password">Show</button>
</div>
<p class="admin-lock-error" id="admin-lock-error" role="alert" hidden></p>
<button class="btn call admin-lock-submit" type="submit" id="admin-unlock">Unlock Admin</button>
</form>
<p class="admin-lock-back"><a href="../index.html">Back to the main site</a></p>
</div></div>
<div id="admin-app" hidden>
<header class="admin-top"><div class="admin-top-in admin-brand">{logo}<div>
<p class="admin-kicker">D.Will Marine client portal</p>
<h1>Photo manager</h1>
<p class="admin-lead">View and edit every photo on the website. Changes save in this browser right away. Use Preview Live Site to check them, then Export a backup or Publish Permanently to GitHub when you want every visitor to see the new photos.</p>
</div></div></header>
<div class="admin-bar"><div class="admin-bar-in">
<a class="btn call" id="preview-site" href="../index.html">Preview Live Site</a>
<button class="btn plank" type="button" id="reset-all">Reset to Default Photos</button>
<button class="btn ghost" type="button" id="export-btn">Export Backup (JSON)</button>
<button class="btn ghost" type="button" id="import-btn">Import Backup (JSON)</button>
<input id="import-file" type="file" accept="application/json" hidden>
<button class="btn ghost" type="button" id="publish-btn">Publish Permanently to GitHub</button>
<button class="btn ghost" type="button" id="admin-lock-btn">Lock</button>
</div></div>
<nav class="admin-jump" id="admin-jump" aria-label="Photo sections"></nav>
<main class="admin-main" id="admin-sections"><p>Loading photos…</p></main>
<div class="toast" id="toast" hidden></div>
<div class="publish" id="publish" hidden>
<div class="publish-card" role="dialog" aria-labelledby="publish-title">
<h2 id="publish-title">Publish Permanently to GitHub</h2>
<p class="note">This commits the current photo overrides to RGWebD/dwillmarinedemo1 so every visitor sees them. The token stays in this browser tab only and is never saved in the website files.</p>
<label>GitHub personal access token<input id="gh-token" type="password" autocomplete="off" placeholder="github_pat_…"></label>
<p class="note" id="publish-status"></p>
<div class="ph-actions">
<button class="btn call" type="button" id="publish-go">Publish current photos</button>
<button class="btn ghost" type="button" id="publish-reset">Publish reset to default photos</button>
<button class="btn ghost" type="button" id="publish-close">Close</button>
</div></div></div>
</div>
<script src="../photo-store.js"></script>
<script src="admin-gate.js"></script>
<script src="admin.js"></script>
</body></html>'''

def admin_redirect():
    return '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow">
<title>Photo manager | D.Will Marine LLC</title>
<link rel="canonical" href="admin/">
<script>
(function(){
  var href = location.href.replace(/admin\\.html(?:$|[?#])/, '');
  location.replace(new URL('admin/', href).href + location.search + location.hash);
})();
</script>
<meta http-equiv="refresh" content="0; url=admin/">
</head><body><p><a href="admin/">Open the photo manager</a></p></body></html>'''
