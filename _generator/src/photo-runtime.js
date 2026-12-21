/* Apply saved photo overrides on every public page. */
(function () {
  window.__dwPhotosReady = (async function () {
    try {
      if (!window.DWPhotos) return;
      await window.DWPhotos.applyAll();
    } catch (err) {
      console.warn('Photo overrides could not be applied', err);
    }
  })();
})();
