(() => {
  const grid = document.querySelector('[data-card-grid]');
  const note = document.querySelector('[data-paper-note]');
  const blocked = document.querySelector('[data-download-note]');
  if (blocked && new URLSearchParams(location.search).get('download') === '1') blocked.hidden = false;

  function applyRegion(region) {
    if (!grid || !region || !Array.isArray(region.order)) return;
    if (note && region.note) note.textContent = region.note;
    for (const id of region.order) {
      const form = grid.querySelector(`form[data-card="${id}"]`);
      if (form) grid.appendChild(form);
    }
    for (const spec of region.cards || []) {
      const form = grid.querySelector(`form[data-card="${spec.id}"]`);
      if (!form) continue;
      const fieldset = form.querySelector('fieldset');
      for (const format of spec.formats || []) {
        const input = form.querySelector(`input[name="format"][value="${format.id}"]`);
        if (input && fieldset) fieldset.appendChild(input.closest('label'));
      }
      const selected = form.querySelector(`input[name="format"][value="${spec.defaultFormat}"]`);
      if (selected) selected.checked = true;
    }
  }

  function applyTogglePaper() {
    if (!window.BMB_REGION) return;
    const uk = window.BMB_REGION.isUK();
    if (note) {
      note.textContent = uk
        ? 'A4 is selected for the UK. US Letter and a phone size are on each card if you need them. The bachelor party card is the US edition, so it starts on US Letter.'
        : 'US Letter is selected. A4 and a phone size are on each card if you need them. The bachelor party card is listed before the UK stag card.';
    }
    if (!grid) return;
    const order = uk
      ? ['speech', 'duties', 'stag', 'bachelor']
      : ['speech', 'duties', 'bachelor', 'stag'];
    for (const id of order) {
      const form = grid.querySelector(`form[data-card="${id}"]`);
      if (form) grid.appendChild(form);
    }
    grid.querySelectorAll('form[data-card]').forEach((form) => {
      const card = form.dataset.card;
      const letterFirst = !uk || card === 'bachelor';
      const wanted = letterFirst ? 'letter' : 'a4';
      const selected = form.querySelector(`input[name="format"][value="${wanted}"]`);
      if (selected) selected.checked = true;
    });
  }

  if (grid) {
    fetch('/api/free-cards/', { headers: { Accept: 'application/json' } })
      .then((res) => (res.ok ? res.json() : null))
      .then((payload) => {
        applyRegion(payload);
        if (window.BMB_REGION && window.BMB_REGION.get() === 'uk') applyTogglePaper();
        else if (window.BMB_REGION && window.BMB_REGION.get() === 'us') applyTogglePaper();
      })
      .catch(() => {});
    window.addEventListener('bmb:region', applyTogglePaper);
  }

  document.querySelectorAll('form[data-card]').forEach((form) => {
    form.addEventListener('submit', async (event) => {
      event.preventDefault();
      const status = form.querySelector('[data-status]');
      const button = form.querySelector('button');
      const format = form.querySelector('input[name="format"]:checked');
      button.disabled = true;
      status.textContent = 'Saving your email…';
      try {
        const res = await fetch('/api/free-cards/', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
          body: JSON.stringify({
            email: form.email.value,
            card: form.dataset.card,
            format: format ? format.value : '',
            consent: form.consent && form.consent.checked ? 'yes' : '',
            company: form.company ? form.company.value : '',
            source: location.pathname.endsWith('/') ? location.pathname : `${location.pathname}/`,
          }),
        });
        const data = await res.json().catch(() => ({}));
        if (!res.ok || !data.ok || !data.downloadUrl) {
          status.textContent = data.message || 'Something went wrong. Email hello@bestmanbackup.com and we will send the card.';
          button.disabled = false;
          return;
        }
        status.textContent = '';
        const link = document.createElement('a');
        link.className = 'btn';
        link.href = data.downloadUrl;
        link.textContent = 'Download your card';
        status.appendChild(link);
        link.click();
      } catch {
        status.textContent = 'Something went wrong. Email hello@bestmanbackup.com and we will send the card.';
        button.disabled = false;
      }
    });
  });
})();
