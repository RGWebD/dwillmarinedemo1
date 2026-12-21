/* Shared photo override store for the public site and /admin. */
(function (global) {
  const LS_KEY = 'dwill-photo-overrides-v1';
  const DB_NAME = 'dwill-photo-admin';
  const DB_STORE = 'blobs';
  const objectUrls = new Map();

  function siteRoot() {
    const scripts = document.querySelectorAll('script[src*="photo-store.js"], script[src*="photo-runtime.js"], script[src*="admin.js"]');
    const src = scripts.length ? scripts[scripts.length - 1].getAttribute('src') : '';
    if (!src) {
      const path = location.pathname.replace(/\/admin\/?$/, '/').replace(/\/[^/]*$/, '/');
      return path.endsWith('/') ? path : path + '/';
    }
    const abs = new URL(src, location.href);
    let root = abs.pathname.replace(/\/admin\/admin\.js$/, '/').replace(/\/photo-(store|runtime)\.js$/, '/');
    if (!root.endsWith('/')) root += '/';
    return root;
  }

  function openDb() {
    return new Promise((resolve, reject) => {
      const req = indexedDB.open(DB_NAME, 1);
      req.onupgradeneeded = () => {
        const db = req.result;
        if (!db.objectStoreNames.contains(DB_STORE)) db.createObjectStore(DB_STORE);
      };
      req.onsuccess = () => resolve(req.result);
      req.onerror = () => reject(req.error);
    });
  }

  async function idbPut(id, blob) {
    const db = await openDb();
    await new Promise((resolve, reject) => {
      const tx = db.transaction(DB_STORE, 'readwrite');
      tx.objectStore(DB_STORE).put(blob, id);
      tx.oncomplete = resolve;
      tx.onerror = () => reject(tx.error);
    });
    db.close();
  }

  async function idbGet(id) {
    const db = await openDb();
    const blob = await new Promise((resolve, reject) => {
      const tx = db.transaction(DB_STORE, 'readonly');
      const req = tx.objectStore(DB_STORE).get(id);
      req.onsuccess = () => resolve(req.result || null);
      req.onerror = () => reject(req.error);
    });
    db.close();
    return blob;
  }

  async function idbDelete(id) {
    const db = await openDb();
    await new Promise((resolve, reject) => {
      const tx = db.transaction(DB_STORE, 'readwrite');
      tx.objectStore(DB_STORE).delete(id);
      tx.oncomplete = resolve;
      tx.onerror = () => reject(tx.error);
    });
    db.close();
  }

  async function idbClear() {
    const db = await openDb();
    await new Promise((resolve, reject) => {
      const tx = db.transaction(DB_STORE, 'readwrite');
      tx.objectStore(DB_STORE).clear();
      tx.oncomplete = resolve;
      tx.onerror = () => reject(tx.error);
    });
    db.close();
  }

  async function idbKeys() {
    const db = await openDb();
    const keys = await new Promise((resolve, reject) => {
      const tx = db.transaction(DB_STORE, 'readonly');
      const req = tx.objectStore(DB_STORE).getAllKeys();
      req.onsuccess = () => resolve(req.result || []);
      req.onerror = () => reject(req.error);
    });
    db.close();
    return keys;
  }

  function readLocal() {
    try {
      const raw = localStorage.getItem(LS_KEY);
      return raw ? JSON.parse(raw) : null;
    } catch (e) {
      return null;
    }
  }

  function writeLocal(data) {
    localStorage.setItem(LS_KEY, JSON.stringify(data));
  }

  function emptyState() {
    return { version: 1, slots: {}, lists: {}, blobs: {} };
  }

  function clone(v) {
    return JSON.parse(JSON.stringify(v));
  }

  async function fetchJson(url) {
    try {
      const res = await fetch(url, { cache: 'no-store' });
      if (!res.ok) return null;
      return await res.json();
    } catch (e) {
      return null;
    }
  }

  async function loadManifest() {
    const root = siteRoot();
    return (await fetchJson(root + 'photos-manifest.json')) || { photos: {}, lists: {}, sections: [], cats: [] };
  }

  async function loadPublished() {
    const root = siteRoot();
    return (await fetchJson(root + 'photo-overrides.json')) || emptyState();
  }

  function mergeState(base, extra) {
    const out = emptyState();
    out.slots = Object.assign({}, (base && base.slots) || {}, (extra && extra.slots) || {});
    out.lists = Object.assign({}, (base && base.lists) || {}, (extra && extra.lists) || {});
    out.blobs = Object.assign({}, (base && base.blobs) || {}, (extra && extra.blobs) || {});
    return out;
  }

  function defaultListItems(manifest, listId) {
    const keys = (manifest.lists && manifest.lists[listId]) || [];
    return keys.map((key, i) => {
      const p = manifest.photos[key] || {};
      const id = listId === 'gallery' ? 'gallery.item.' + key : listId + '.' + i;
      return {
        id,
        key,
        alt: p.alt || '',
        cat: p.cat || 'covered',
        src: p.src || '',
        srcSmall: p.srcSmall || p.src || '',
        srcset: p.srcset || '',
        w: p.w || 1200,
        h: p.h || 900,
        removed: false
      };
    });
  }

  function defaultSlot(manifest, slotId) {
    for (const sec of manifest.sections || []) {
      for (const g of sec.groups || []) {
        for (const s of g.slots || []) {
          if (s.id === slotId) return clone(s);
        }
      }
    }
    return null;
  }

  async function blobUrl(id) {
    if (objectUrls.has(id)) return objectUrls.get(id);
    const blob = await idbGet(id);
    if (!blob) return '';
    const url = URL.createObjectURL(blob);
    objectUrls.set(id, url);
    return url;
  }

  function resolvePath(src, root) {
    if (!src) return '';
    if (/^(https?:|data:|blob:)/.test(src)) return src;
    if (src.startsWith('/')) return src;
    return root + src.replace(/^\.\//, '');
  }

  async function resolveSrc(item, root) {
    if (!item) return '';
    if (item.removed) return '';
    if (item.blobId) {
      const local = await blobUrl(item.blobId);
      if (local) return local;
    }
    if (item.url) return item.url;
    if (item.file) return resolvePath(item.file, root);
    if (item.src) return resolvePath(item.src, root);
    return '';
  }

  async function compressImage(file, maxEdge, quality) {
    maxEdge = maxEdge || 1600;
    quality = quality == null ? 0.82 : quality;
    const bmp = await createImageBitmap(file);
    let w = bmp.width, h = bmp.height;
    const scale = Math.min(1, maxEdge / Math.max(w, h));
    w = Math.max(1, Math.round(w * scale));
    h = Math.max(1, Math.round(h * scale));
    const canvas = document.createElement('canvas');
    canvas.width = w;
    canvas.height = h;
    const ctx = canvas.getContext('2d');
    ctx.drawImage(bmp, 0, 0, w, h);
    if (bmp.close) bmp.close();
    const webpOk = canvas.toDataURL('image/webp').indexOf('data:image/webp') === 0;
    const type = webpOk ? 'image/webp' : 'image/jpeg';
    const blob = await new Promise((resolve) => canvas.toBlob(resolve, type, quality));
    return { blob: blob || file, w, h, type: (blob && blob.type) || type };
  }

  function uid(prefix) {
    return (prefix || 'p') + '-' + Date.now().toString(36) + '-' + Math.random().toString(36).slice(2, 8);
  }

  async function effectiveState() {
    const published = await loadPublished();
    const local = readLocal();
    if (local && local.local) return mergeState(published, local);
    return mergeState(emptyState(), published);
  }

  async function applyToImage(img, item, root) {
    if (!img || !item) return;
    if (item.removed) {
      img.removeAttribute('srcset');
      img.removeAttribute('src');
      img.alt = '';
      const wrap = img.closest('.sc-img, .tz-img, .fit-img, .ar-img, .slipframe, .lf-slide, .gi') || img.parentElement;
      if (wrap) wrap.classList.add('photo-empty');
      img.hidden = true;
      return;
    }
    const src = await resolveSrc(item, root);
    if (!src) return;
    img.hidden = false;
    const wrap = img.closest('.photo-empty');
    if (wrap) wrap.classList.remove('photo-empty');
    img.src = src;
    if (item.url || item.blobId || item.file) {
      img.removeAttribute('srcset');
    } else if (item.srcset) {
      const depth = root === siteRoot() ? '' : '';
      img.srcset = item.srcset.split(',').map((part) => {
        const bits = part.trim().split(/\s+/);
        bits[0] = resolvePath(bits[0], root);
        return bits.join(' ');
      }).join(', ');
    }
    if (item.alt != null) img.alt = item.alt;
    if (item.w) img.width = item.w;
    if (item.h) img.height = item.h;
    const fig = img.closest('[data-label]');
    if (fig && item.alt) fig.setAttribute('data-label', item.alt);
    const btn = img.closest('.gi');
    if (btn) {
      btn.dataset.full = src;
      btn.dataset.alt = item.alt || img.alt || '';
      btn.setAttribute('aria-label', 'Open photo: ' + (item.alt || img.alt || 'photo'));
      if (item.cat) {
        btn.dataset.c = item.cat;
        btn.className = btn.className.replace(/\bg-\w+\b/g, '').trim() + ' gi g-' + item.cat;
      }
    }
  }

  function itemFromSlotOverride(manifest, slotId, override) {
    const base = defaultSlot(manifest, slotId) || { id: slotId, alt: '', src: '', srcset: '' };
    return Object.assign({}, base, override || {});
  }

  async function listItems(manifest, state, listId) {
    if (state.lists && state.lists[listId]) {
      return state.lists[listId].filter((x) => !x.removed);
    }
    const items = defaultListItems(manifest, listId);
    return items.map((item) => Object.assign(item, (state.slots && state.slots[item.id]) || {}));
  }

  function galleryButton(item, src) {
    const btn = document.createElement('button');
    btn.className = 'gi g-' + (item.cat || 'covered');
    btn.dataset.photoItem = item.id;
    btn.dataset.c = item.cat || 'covered';
    btn.dataset.full = src;
    btn.dataset.alt = item.alt || '';
    btn.setAttribute('aria-label', 'Open photo: ' + (item.alt || 'photo'));
    const img = document.createElement('img');
    img.src = src;
    img.alt = item.alt || '';
    img.loading = 'lazy';
    img.decoding = 'async';
    img.dataset.photoSlot = item.id;
    if (item.key) img.dataset.photoKey = item.key;
    if (item.w) img.width = item.w;
    if (item.h) img.height = item.h;
    btn.appendChild(img);
    return btn;
  }

  function heroFigure(item, src, on) {
    const fig = document.createElement('figure');
    fig.className = 'lf-slide' + (on ? ' on' : '');
    fig.dataset.photoItem = item.id;
    fig.dataset.label = item.alt || '';
    const img = document.createElement('img');
    img.src = src;
    img.alt = item.alt || '';
    img.decoding = 'async';
    if (!on) img.loading = 'lazy';
    else img.setAttribute('fetchpriority', 'high');
    img.dataset.photoSlot = item.id;
    if (item.key) img.dataset.photoKey = item.key;
    fig.appendChild(img);
    return fig;
  }

  async function rebuildList(container, manifest, state, root) {
    const listId = container.getAttribute('data-photo-list');
    const items = await listItems(manifest, state, listId);
    const resolved = [];
    for (const item of items) {
      const merged = Object.assign({}, item, (state.slots && state.slots[item.id]) || {});
      if (merged.removed) continue;
      const src = await resolveSrc(merged, root);
      if (!src) continue;
      resolved.push({ item: merged, src });
    }
    if (container.classList.contains('lf-frame')) {
      container.innerHTML = '';
      resolved.forEach((row, i) => container.appendChild(heroFigure(row.item, row.src, i === 0)));
      const lift = container.closest('.lift');
      if (lift && !resolved.length) lift.classList.add('photo-empty');
      else if (lift) lift.classList.remove('photo-empty');
      return;
    }
    container.innerHTML = '';
    resolved.forEach((row) => container.appendChild(galleryButton(row.item, row.src)));
    if (listId === 'gallery') {
      const total = resolved.length;
      const count = document.querySelector('.gal-count');
      if (count) count.textContent = 'Showing ' + total + ' photos';
      document.querySelectorAll('.chip').forEach((chip) => {
        const f = chip.dataset.f;
        const n = f === 'all' ? total : resolved.filter((r) => r.item.cat === f).length;
        const span = chip.querySelector('span');
        if (span) span.textContent = String(n);
      });
      const tag = document.querySelector('.sf-tag');
      if (tag && /PHOTOS/.test(tag.textContent)) tag.textContent = total + ' PHOTOS';
    }
  }

  async function applyAll() {
    const root = siteRoot();
    const manifest = await loadManifest();
    const state = await effectiveState();
    const hasLocal = !!(readLocal() && readLocal().local);
    const hasPublished = !!(state && ((state.slots && Object.keys(state.slots).length) || (state.lists && Object.keys(state.lists).length)));
    if (!hasLocal && !hasPublished) return { manifest, state };

    const lists = document.querySelectorAll('[data-photo-list]');
    for (const el of lists) await rebuildList(el, manifest, state, root);

    const imgs = document.querySelectorAll('img[data-photo-slot]');
    for (const img of imgs) {
      if (img.closest('[data-photo-list]')) continue;
      const slotId = img.getAttribute('data-photo-slot');
      const override = state.slots && state.slots[slotId];
      if (!override) continue;
      const item = itemFromSlotOverride(manifest, slotId, override);
      await applyToImage(img, item, root);
    }
    return { manifest, state };
  }

  global.DWPhotos = {
    LS_KEY,
    siteRoot,
    emptyState,
    readLocal,
    writeLocal,
    loadManifest,
    loadPublished,
    effectiveState,
    defaultListItems,
    defaultSlot,
    listItems,
    resolveSrc,
    resolvePath,
    compressImage,
    idbPut,
    idbGet,
    idbDelete,
    idbClear,
    idbKeys,
    blobUrl,
    uid,
    applyAll,
    applyToImage,
    clone
  };
})(window);
