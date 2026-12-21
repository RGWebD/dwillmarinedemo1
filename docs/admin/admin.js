/* D.Will Marine photo admin */
(function () {
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const P = window.DWPhotos;
  let manifest = null;
  let state = P.emptyState();
  const root = P.siteRoot();

  function toast(msg) {
    const el = $('#toast');
    el.textContent = msg;
    el.hidden = false;
    clearTimeout(toast._t);
    toast._t = setTimeout(() => { el.hidden = true; }, 2800);
  }

  function save() {
    state.local = true;
    state.version = 1;
    P.writeLocal(state);
  }

  function slotOverride(id) {
    return (state.slots && state.slots[id]) || null;
  }

  function currentSlot(slot) {
    return Object.assign({}, slot, slotOverride(slot.id) || {});
  }

  async function currentList(listId) {
    if (state.lists && state.lists[listId]) return P.clone(state.lists[listId]);
    const items = P.defaultListItems(manifest, listId);
    return items.map((item) => Object.assign(item, slotOverride(item.id) || {}));
  }

  async function previewSrc(item) {
    return (await P.resolveSrc(item, root)) || P.resolvePath(item.srcSmall || item.src, root);
  }

  function catOptions(selected) {
    return (manifest.cats || []).filter((c) => c.id !== 'all').map((c) =>
      `<option value="${c.id}"${c.id === selected ? ' selected' : ''}>${c.label}</option>`
    ).join('');
  }

  function cardHtml(item, opts) {
    opts = opts || {};
    const removed = !!item.removed;
    return `<article class="ph-card${removed ? ' is-removed' : ''}" draggable="${opts.list ? 'true' : 'false'}" data-id="${item.id}" data-list="${opts.listId || ''}">
      <div class="ph-thumb">${removed ? '<p class="ph-gone">Photo removed</p>' : `<img alt="${escapeAttr(item.alt || '')}" data-preview="${item.id}">`}</div>
      <div class="ph-body">
        <p class="ph-label">${escapeHtml(item.label || item.alt || 'Photo')}</p>
        <label>Alt text<input type="text" data-alt value="${escapeAttr(item.alt || '')}"></label>
        ${opts.category ? `<label>Gallery category<select data-cat>${catOptions(item.cat)}</select></label>` : ''}
        <label>Replace with image URL<input type="url" data-url placeholder="https://…" value="${escapeAttr(item.url || '')}"></label>
        <div class="ph-drop" data-drop>
          <input type="file" accept="image/*" data-file hidden>
          <button type="button" class="btn ghost sm" data-pick>Upload photo</button>
          <span>or drop a photo here</span>
        </div>
        <div class="ph-actions">
          ${opts.list ? '<button type="button" class="btn ghost sm" data-up>Move up</button><button type="button" class="btn ghost sm" data-down>Move down</button>' : ''}
          <button type="button" class="btn ghost sm" data-remove>${removed ? 'Restore photo' : 'Remove photo'}</button>
          <button type="button" class="btn ghost sm" data-reset>Reset this photo</button>
        </div>
      </div>
    </article>`;
  }

  function escapeHtml(s) {
    return String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  }
  function escapeAttr(s) { return escapeHtml(s); }

  async function fillPreviews(scope) {
    const cards = $$('.ph-card', scope || document);
    for (const card of cards) {
      const img = $('img[data-preview]', card);
      if (!img) continue;
      const item = await findItem(card.dataset.id, card.dataset.list);
      if (!item || item.removed) continue;
      img.src = await previewSrc(item);
    }
  }

  async function findItem(id, listId) {
    if (listId) {
      const items = await currentList(listId);
      return items.find((x) => x.id === id) || null;
    }
    const base = P.defaultSlot(manifest, id);
    return base ? currentSlot(base) : null;
  }

  async function render() {
    const host = $('#admin-sections');
    host.innerHTML = '';
    for (const sec of manifest.sections) {
      const section = document.createElement('section');
      section.className = 'admin-sec';
      section.id = sec.id;
      section.innerHTML = `<div class="admin-sec-h"><h2>${escapeHtml(sec.heading)}</h2>
        <div class="admin-sec-tools">
          <a class="btn ghost sm" href="${root + (sec.page === 'index.html' ? '' : sec.page)}" target="_blank" rel="noopener">Open this page</a>
          <button type="button" class="btn ghost sm" data-reset-section="${sec.id}">Reset this section</button>
        </div></div>`;
      for (const group of sec.groups) {
        const g = document.createElement('div');
        g.className = 'admin-group';
        g.dataset.group = group.id;
        g.innerHTML = `<h3>${escapeHtml(group.heading)}</h3><p class="admin-help">${escapeHtml(group.help || '')}</p>`;
        const grid = document.createElement('div');
        grid.className = 'ph-grid';
        grid.dataset.list = group.listId || '';
        if (group.kind === 'list') {
          const items = await currentList(group.listId);
          items.forEach((item, i) => {
            item.label = item.label || `${group.heading}, photo ${i + 1} of ${items.length}`;
            grid.insertAdjacentHTML('beforeend', cardHtml(item, { list: true, listId: group.listId, category: !!group.hasCategory }));
          });
          if (group.allowAdd) {
            g.appendChild(grid);
            g.insertAdjacentHTML('beforeend', addPanel(group));
          } else {
            g.appendChild(grid);
          }
        } else {
          group.slots.forEach((slot) => {
            grid.insertAdjacentHTML('beforeend', cardHtml(currentSlot(slot), { list: false }));
          });
          g.appendChild(grid);
        }
        section.appendChild(g);
      }
      host.appendChild(section);
    }
    await fillPreviews(host);
  }

  function addPanel(group) {
    return `<div class="add-panel" data-add="${group.listId}">
      <h4>Add a new photo</h4>
      <p>Upload from this computer or phone, or paste an image URL. New photos are resized and compressed automatically.</p>
      <div class="ph-drop" data-drop>
        <input type="file" accept="image/*" multiple data-file hidden>
        <button type="button" class="btn plank sm" data-pick>Upload photos</button>
        <span>or drop photos here</span>
      </div>
      <label>Or add from image URL<input type="url" data-add-url placeholder="https://…"></label>
      <label>Alt text for the new photo<input type="text" data-add-alt placeholder="Describe the photo"></label>
      ${group.hasCategory ? `<label>Gallery category<select data-add-cat>${catOptions('covered')}</select></label>` : ''}
      <button type="button" class="btn call sm" data-add-url-btn>Add photo from URL</button>
    </div>`;
  }

  function bind(host) {
    host.addEventListener('click', onClick);
    host.addEventListener('change', onChange);
    host.addEventListener('input', onInput);
    host.addEventListener('dragstart', onDragStart);
    host.addEventListener('dragover', onDragOver);
    host.addEventListener('drop', onDrop);
    $$('[data-drop]', host).forEach((zone) => {
      zone.addEventListener('dragover', (e) => { e.preventDefault(); zone.classList.add('over'); });
      zone.addEventListener('dragleave', () => zone.classList.remove('over'));
      zone.addEventListener('drop', async (e) => {
        e.preventDefault();
        zone.classList.remove('over');
        const files = [...(e.dataTransfer.files || [])].filter((f) => f.type.startsWith('image/'));
        if (!files.length) return;
        const add = zone.closest('[data-add]');
        if (add) {
          for (const file of files) await addUploaded(add.dataset.add, file, add);
        } else {
          const card = zone.closest('.ph-card');
          if (card && files[0]) await replaceWithFile(card, files[0]);
        }
      });
    });
  }

  async function onClick(e) {
    const btn = e.target.closest('button');
    if (!btn) return;
    const card = btn.closest('.ph-card');
    if (btn.matches('[data-pick]')) {
      const input = $('input[data-file]', btn.closest('[data-drop]'));
      if (input) input.click();
      return;
    }
    if (btn.matches('[data-reset-section]')) {
      await resetSection(btn.getAttribute('data-reset-section'));
      return;
    }
    if (btn.matches('[data-add-url-btn]')) {
      const panel = btn.closest('[data-add]');
      await addFromUrl(panel);
      return;
    }
    if (!card) return;
    if (btn.matches('[data-remove]')) {
      await toggleRemove(card);
    } else if (btn.matches('[data-reset]')) {
      await resetItem(card);
    } else if (btn.matches('[data-up]')) {
      await moveItem(card, -1);
    } else if (btn.matches('[data-down]')) {
      await moveItem(card, 1);
    }
  }

  async function onChange(e) {
    const input = e.target;
    if (input.matches('input[data-file]')) {
      const files = [...input.files || []];
      const add = input.closest('[data-add]');
      if (add) {
        for (const file of files) await addUploaded(add.dataset.add, file, add);
      } else {
        const card = input.closest('.ph-card');
        if (card && files[0]) await replaceWithFile(card, files[0]);
      }
      input.value = '';
      return;
    }
    const card = input.closest('.ph-card');
    if (!card) return;
    if (input.matches('[data-cat]')) await updateItem(card, { cat: input.value });
  }

  let inputTimer = null;
  function onInput(e) {
    const card = e.target.closest('.ph-card');
    if (!card) return;
    if (e.target.matches('[data-alt]')) {
      clearTimeout(inputTimer);
      inputTimer = setTimeout(() => updateItem(card, { alt: e.target.value }), 250);
    }
    if (e.target.matches('[data-url]')) {
      clearTimeout(inputTimer);
      inputTimer = setTimeout(() => {
        const url = e.target.value.trim();
        if (url) updateItem(card, { url, blobId: null, file: null });
      }, 400);
    }
  }

  async function updateItem(card, patch) {
    const listId = card.dataset.list;
    if (listId) {
      const items = await currentList(listId);
      const i = items.findIndex((x) => x.id === card.dataset.id);
      if (i < 0) return;
      items[i] = Object.assign({}, items[i], patch);
      state.lists[listId] = items;
    } else {
      state.slots[card.dataset.id] = Object.assign({}, slotOverride(card.dataset.id) || {}, patch);
    }
    save();
    const img = $('img[data-preview]', card);
    if (img && !patch.removed) {
      const item = await findItem(card.dataset.id, listId);
      img.src = await previewSrc(item);
    }
    toast('Saved. Open Preview Live Site to see it.');
  }

  async function replaceWithFile(card, file) {
    toast('Compressing photo…');
    const packed = await P.compressImage(file);
    const blobId = P.uid('blob');
    await P.idbPut(blobId, packed.blob);
    await updateItem(card, {
      blobId,
      url: null,
      file: null,
      src: null,
      srcset: null,
      w: packed.w,
      h: packed.h,
      removed: false
    });
    await render();
  }

  async function addUploaded(listId, file, panel) {
    toast('Compressing photo…');
    const packed = await P.compressImage(file);
    const blobId = P.uid('blob');
    await P.idbPut(blobId, packed.blob);
    const items = await currentList(listId);
    const alt = ($('[data-add-alt]', panel) && $('[data-add-alt]', panel).value.trim()) || file.name.replace(/\.[^.]+$/, '');
    const cat = ($('[data-add-cat]', panel) && $('[data-add-cat]', panel).value) || 'covered';
    items.push({
      id: P.uid(listId.replace(/\./g, '-')),
      key: null,
      alt,
      cat,
      blobId,
      w: packed.w,
      h: packed.h,
      removed: false
    });
    state.lists[listId] = items;
    save();
    await render();
    toast('Photo added.');
  }

  async function addFromUrl(panel) {
    const url = $('[data-add-url]', panel).value.trim();
    if (!url) { toast('Enter an image URL first.'); return; }
    const items = await currentList(panel.dataset.add);
    const alt = $('[data-add-alt]', panel).value.trim() || 'D.Will Marine project photo';
    const catEl = $('[data-add-cat]', panel);
    items.push({
      id: P.uid(panel.dataset.add.replace(/\./g, '-')),
      key: null,
      alt,
      cat: catEl ? catEl.value : 'covered',
      url,
      removed: false
    });
    state.lists[panel.dataset.add] = items;
    save();
    await render();
    toast('Photo added.');
  }

  async function toggleRemove(card) {
    const item = await findItem(card.dataset.id, card.dataset.list);
    if (!item) return;
    if (card.dataset.list) {
      const items = await currentList(card.dataset.list);
      const i = items.findIndex((x) => x.id === card.dataset.id);
      if (i < 0) return;
      if (items[i].removed) items[i].removed = false;
      else items.splice(i, 1);
      state.lists[card.dataset.list] = items;
      save();
      await render();
      toast('Gallery updated.');
      return;
    }
    await updateItem(card, { removed: !item.removed });
    await render();
  }

  async function resetItem(card) {
    const listId = card.dataset.list;
    if (listId) {
      delete state.lists[listId];
      const defaults = P.defaultListItems(manifest, listId);
      defaults.forEach((d) => { delete state.slots[d.id]; });
    } else {
      delete state.slots[card.dataset.id];
    }
    save();
    await render();
    toast('Photo reset.');
  }

  async function resetSection(secId) {
    const sec = manifest.sections.find((s) => s.id === secId);
    if (!sec) return;
    for (const g of sec.groups) {
      if (g.listId) delete state.lists[g.listId];
      (g.slots || []).forEach((s) => { delete state.slots[s.id]; });
    }
    save();
    await render();
    toast('Section reset.');
  }

  async function moveItem(card, dir) {
    const items = await currentList(card.dataset.list);
    const i = items.findIndex((x) => x.id === card.dataset.id);
    const j = i + dir;
    if (i < 0 || j < 0 || j >= items.length) return;
    const tmp = items[i]; items[i] = items[j]; items[j] = tmp;
    state.lists[card.dataset.list] = items;
    save();
    await render();
  }

  let dragId = null, dragList = null;
  function onDragStart(e) {
    const card = e.target.closest('.ph-card[draggable="true"]');
    if (!card) return;
    dragId = card.dataset.id;
    dragList = card.dataset.list;
    e.dataTransfer.effectAllowed = 'move';
  }
  function onDragOver(e) {
    const card = e.target.closest('.ph-card[draggable="true"]');
    if (card && card.dataset.list === dragList) e.preventDefault();
  }
  async function onDrop(e) {
    const card = e.target.closest('.ph-card[draggable="true"]');
    if (!card || !dragId || card.dataset.list !== dragList) return;
    e.preventDefault();
    const items = await currentList(dragList);
    const from = items.findIndex((x) => x.id === dragId);
    const to = items.findIndex((x) => x.id === card.dataset.id);
    if (from < 0 || to < 0 || from === to) return;
    const [moved] = items.splice(from, 1);
    items.splice(to, 0, moved);
    state.lists[dragList] = items;
    save();
    await render();
  }

  async function resetAll() {
    if (!confirm('Reset every photo on this browser back to the default website photos?')) return;
    localStorage.removeItem(P.LS_KEY);
    await P.idbClear();
    state = P.emptyState();
    await render();
    toast('Default photos restored on this browser.');
  }

  async function exportBackup() {
    const blobs = {};
    const keys = await P.idbKeys();
    for (const key of keys) {
      const blob = await P.idbGet(key);
      if (!blob) continue;
      blobs[key] = await blobToDataUrl(blob);
    }
    const payload = Object.assign({}, state, { blobs, exportedAt: new Date().toISOString() });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([JSON.stringify(payload)], { type: 'application/json' }));
    a.download = 'dwill-photo-backup.json';
    a.click();
    toast('Backup downloaded.');
  }

  function blobToDataUrl(blob) {
    return new Promise((resolve, reject) => {
      const r = new FileReader();
      r.onload = () => resolve(r.result);
      r.onerror = reject;
      r.readAsDataURL(blob);
    });
  }

  async function importBackup(file) {
    const text = await file.text();
    const data = JSON.parse(text);
    await P.idbClear();
    const blobs = data.blobs || {};
    for (const [id, dataUrl] of Object.entries(blobs)) {
      const blob = await (await fetch(dataUrl)).blob();
      await P.idbPut(id, blob);
    }
    state = { version: 1, local: true, slots: data.slots || {}, lists: data.lists || {}, blobs: {} };
    save();
    await render();
    toast('Backup imported.');
  }

  function openPublish() { $('#publish').hidden = false; }
  function closePublish() { $('#publish').hidden = true; }

  async function publish(resetDefaults) {
    const token = $('#gh-token').value.trim();
    const status = $('#publish-status');
    if (!token) { status.textContent = 'Paste a GitHub personal access token first.'; return; }
    status.textContent = 'Publishing…';
    try {
      const files = await buildPublishFiles(resetDefaults);
      await commitFiles(token, files, resetDefaults ? 'Reset website photos to defaults' : 'Update website photos from /admin');
      status.textContent = 'Published. GitHub Pages usually updates within a minute.';
      toast('Published to GitHub.');
    } catch (err) {
      status.textContent = 'Publish failed: ' + (err && err.message ? err.message : err);
    }
  }

  async function buildPublishFiles(resetDefaults) {
    const files = [];
    if (resetDefaults) {
      files.push({ path: 'docs/photo-overrides.json', content: JSON.stringify(P.emptyState(), null, 2) });
      return files;
    }
    const published = P.clone(state);
    published.local = false;
    const used = new Set();
    async function materialize(item) {
      if (!item || !item.blobId) return item;
      const blob = await P.idbGet(item.blobId);
      if (!blob) return item;
      const ext = (blob.type || '').includes('png') ? 'png' : (blob.type || '').includes('jpeg') ? 'jpg' : 'webp';
      const path = `docs/img/uploads/${item.blobId}.${ext}`;
      files.push({ path, content: blob, binary: true });
      used.add(item.blobId);
      const next = Object.assign({}, item);
      next.file = `img/uploads/${item.blobId}.${ext}`;
      next.src = next.file;
      next.srcset = '';
      delete next.blobId;
      return next;
    }
    for (const [id, slot] of Object.entries(published.slots || {})) {
      published.slots[id] = await materialize(slot);
    }
    for (const [listId, items] of Object.entries(published.lists || {})) {
      const next = [];
      for (const item of items) next.push(await materialize(item));
      published.lists[listId] = next;
    }
    files.push({ path: 'docs/photo-overrides.json', content: JSON.stringify(published, null, 2) });
    return files;
  }

  async function gh(token, url, opts) {
    const res = await fetch('https://api.github.com' + url, Object.assign({
      headers: {
        Accept: 'application/vnd.github+json',
        Authorization: 'Bearer ' + token,
        'X-GitHub-Api-Version': '2022-11-28'
      }
    }, opts || {}));
    const data = await res.json().catch(() => ({}));
    if (!res.ok) throw new Error(data.message || ('GitHub error ' + res.status));
    return data;
  }

  async function commitFiles(token, files, message) {
    const repo = (manifest && manifest.repo) || 'RGWebD/dwillmarinedemo1';
    const ref = await gh(token, `/repos/${repo}/git/ref/heads/main`);
    const commit = await gh(token, `/repos/${repo}/git/commits/${ref.object.sha}`);
    const tree = [];
    for (const file of files) {
      let content, encoding = 'utf-8';
      if (file.binary) {
        content = await blobToBase64(file.content);
        encoding = 'base64';
      } else {
        content = file.content;
      }
      const blob = await gh(token, `/repos/${repo}/git/blobs`, {
        method: 'POST',
        body: JSON.stringify({ content, encoding })
      });
      tree.push({ path: file.path, mode: '100644', type: 'blob', sha: blob.sha });
    }
    const newTree = await gh(token, `/repos/${repo}/git/trees`, {
      method: 'POST',
      body: JSON.stringify({ base_tree: commit.tree.sha, tree })
    });
    const newCommit = await gh(token, `/repos/${repo}/git/commits`, {
      method: 'POST',
      body: JSON.stringify({ message, tree: newTree.sha, parents: [ref.object.sha] })
    });
    await gh(token, `/repos/${repo}/git/refs/heads/main`, {
      method: 'PATCH',
      body: JSON.stringify({ sha: newCommit.sha })
    });
  }

  function blobToBase64(blob) {
    return new Promise((resolve, reject) => {
      const r = new FileReader();
      r.onload = () => resolve(String(r.result).split(',')[1]);
      r.onerror = reject;
      r.readAsDataURL(blob);
    });
  }

  async function boot() {
    if (/\/admin$/.test(location.pathname)) {
      location.replace(location.pathname + '/' + location.search + location.hash);
      return;
    }
    manifest = await P.loadManifest();
    const local = P.readLocal();
    const published = await P.loadPublished();
    state = local && local.local ? Object.assign(P.emptyState(), local) : Object.assign(P.emptyState(), published, { local: false });
    if (!state.slots) state.slots = {};
    if (!state.lists) state.lists = {};
    const jump = $('#admin-jump');
    jump.innerHTML = manifest.sections.map((s) => `<a href="#${s.id}">${escapeHtml(s.heading.replace('These are the photos ', ''))}</a>`).join('');
    bind($('#admin-sections'));
    await render();
    $('#preview-site').href = root;
    $('#reset-all').onclick = resetAll;
    $('#export-btn').onclick = exportBackup;
    $('#import-btn').onclick = () => $('#import-file').click();
    $('#import-file').onchange = (e) => { if (e.target.files[0]) importBackup(e.target.files[0]); };
    $('#publish-btn').onclick = openPublish;
    $('#publish-close').onclick = closePublish;
    $('#publish-go').onclick = () => publish(false);
    $('#publish-reset').onclick = () => publish(true);
  }

  let started = false;
  function startAdmin() {
    if (started) return;
    started = true;
    boot().catch((err) => {
      console.error(err);
      const host = $('#admin-sections');
      if (host) host.innerHTML = '<p>The photo manager could not load. Refresh the page and try again.</p>';
    });
  }
  window.DWAdminStart = startAdmin;
  if (window.DWAdminGate && window.DWAdminGate.isUnlocked()) startAdmin();
  else document.addEventListener('dwill-admin-unlocked', startAdmin);
})();
