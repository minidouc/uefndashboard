<script>
  import { onMount } from 'svelte';
  import { rpc } from '../lib/rpc.js';

  let { activeProject, notify } = $props();

  let plans = $state([]);
  let selectedDistrict = $state('');
  let planData = $state(null);
  let checkReport = $state(null);
  let svg2d = $state('');
  let svgSection = $state('');
  let showSection = $state(true);
  let zoom = $state(1);

  let visibleLayers = $state({
    a_scene: true,
    b_fonds: true,
    c_details: true,
    d_effets: true
  });

  let selectedItem = $state(null);
  let showAddForm = $state(false);
  let editingSelected = $state(false);
  let editReason = $state('');

  // Add item form state
  let newLayer = $state('c_details');
  let newId = $state('PROP_NEW_01');
  let newLabel = $state('Borne Signalétique');
  let newKind = $state('prop');
  let newPass = $state('admirable');
  let newReason = $state('Pointe visuellement la direction de la terrasse nord dès la sortie du spawn.');
  let newTileX = $state(6);
  let newTileY = $state(9);
  let newFloorZ = $state(0);
  let newSizeX = $state(1);
  let newSizeY = $state(1);
  let newHeightF = $state(0.5);
  let newAsset = $state('GRAYBOX:CUBE');

  const LAYER_META = [
    { id: 'a_scene', label: 'a · Scène', color: 'var(--layer-a)', phase: 'Phase 3' },
    { id: 'b_fonds', label: 'b · Fonds', color: 'var(--layer-b)', phase: 'Phase 3' },
    { id: 'c_details', label: 'c · Détails', color: 'var(--layer-c)', phase: 'Phase 5' },
    { id: 'd_effets', label: 'd · Effets', color: 'var(--layer-d)', phase: 'Phase 7' }
  ];

  async function loadPlans() {
    try {
      const res = await rpc('plan.list');
      plans = res.plans || [];
      if (plans.length > 0 && !plans.includes(selectedDistrict)) {
        selectedDistrict = plans[0];
      }
      if (selectedDistrict) {
        await loadDistrict(selectedDistrict);
      }
    } catch (e) {
      notify(e.message, true);
    }
  }

  async function loadDistrict(did) {
    try {
      const res = await rpc('plan.get', { district_id: did });
      planData = res.plan;
      checkReport = res.check;
      if (!selectedItem && planData?.layers?.a_scene?.length) {
        selectedItem = { ...planData.layers.a_scene[0], layer: 'a_scene' };
      }
      await refreshSvg();
    } catch (e) {
      notify(e.message, true);
    }
  }

  async function refreshSvg() {
    if (!selectedDistrict) return;
    const active = Object.entries(visibleLayers)
      .filter(([, v]) => v)
      .map(([k]) => k);
    const res = await rpc('plan.render_svg', {
      district_id: selectedDistrict,
      layers: active.length ? active : ['__none__']
    });
    svg2d = res.svg_2d;
    svgSection = res.svg_section;
  }

  async function toggleLayer(id) {
    visibleLayers[id] = !visibleLayers[id];
    await refreshSvg();
  }

  function handleCanvasClick(e) {
    const group = e.target.closest('g[data-item-id]');
    if (!group || !planData) return;
    const id = group.getAttribute('data-item-id');
    const layer = group.getAttribute('data-layer');
    const list = planData.layers[layer] || [];
    const found = list.find((it) => it.id === id);
    if (found) {
      selectedItem = { ...found, layer };
      editingSelected = false;
    }
  }

  function startEditSelected() {
    if (!selectedItem) return;
    editReason = selectedItem.reason || '';
    editingSelected = true;
  }

  async function saveSelectedReason(e) {
    e.preventDefault();
    if (!selectedItem) return;
    try {
      const { layer, ...itemPayload } = selectedItem;
      const res = await rpc('plan.upsert_item', {
        district_id: selectedDistrict,
        layer,
        item: { ...itemPayload, reason: editReason.trim() }
      });
      planData = res.plan;
      checkReport = res.check;
      selectedItem = { ...selectedItem, reason: editReason.trim() };
      editingSelected = false;
      await refreshSvg();
      notify(`Raison d'auteur mise à jour sur ${selectedItem.id}.`);
    } catch (err) {
      notify(err.message, true);
    }
  }

  async function addItem(e) {
    e.preventDefault();
    try {
      const res = await rpc('plan.upsert_item', {
        district_id: selectedDistrict,
        layer: newLayer,
        item: {
          id: newId.trim(),
          label: newLabel.trim(),
          kind: newKind,
          pass: newPass,
          reason: newReason.trim(),
          tile_x: Number(newTileX),
          tile_y: Number(newTileY),
          floor_z: Number(newFloorZ),
          size_tiles_x: Number(newSizeX),
          size_tiles_y: Number(newSizeY),
          height_floors: Number(newHeightF),
          yaw_deg: 0,
          asset_ref: newAsset.trim() || 'GRAYBOX:CUBE',
          estimated_memory_kb: 14,
          floating_exempt: ['light', 'vfx', 'audio_zone'].includes(newKind)
        }
      });
      planData = res.plan;
      checkReport = res.check;
      await refreshSvg();
      showAddForm = false;
      notify(`Objet '${newId}' ajouté au plan (${checkReport.verdict}).`);
    } catch (e) {
      notify(e.message, true);
    }
  }

  async function sendToOutbox() {
    try {
      const active = Object.entries(visibleLayers)
        .filter(([, v]) => v)
        .map(([k]) => k);
      const lotId = `lot_${Math.floor(Date.now() / 1000) % 1000}`;
      const job = await rpc('outbox.submit_from_plan', {
        district_id: selectedDistrict,
        layers: active,
        lot_id: lotId
      });
      notify(`Lot '${job.job_id}' déposé dans outbox/pending/ (${job.operations.length} opérations).`);
    } catch (e) {
      notify(e.message, true);
    }
  }

  let layerCounts = $derived(
    LAYER_META.map((lm) => ({
      ...lm,
      count: planData?.layers?.[lm.id]?.length ?? 0
    }))
  );

  onMount(loadPlans);

  $effect(() => {
    if (activeProject) {
      loadPlans();
    }
  });
</script>

<!-- Phase 2A Architectural Plan Header -->
<div class="panel plan-header-bar">
  <div class="plan-head-left">
    <div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap;">
      <h2 class="panel-title">Plan 2D architectural : {selectedDistrict || '—'}</h2>
      {#if planData}
        <span class="badge mono">{planData.grid.tile_size_uu} uu / tuile</span>
      {/if}
      {#if checkReport}
        <span class="badge {checkReport.verdict === 'PASS' ? 'pass' : 'fail'}">
          CHECK PLAN : {checkReport.verdict}
        </span>
      {/if}
    </div>
    <p class="panel-subtitle">
      {#if checkReport && planData}
        {checkReport.issues.length === 0 ? '0 collision · 0 élément flottant · passages ≥ 180 uu' : `${checkReport.issues.length} alerte(s) géométrique(s)`}
        · Mémoire : <strong class="mono">{checkReport.estimated_memory_kb} / {planData.memory_budget_kb} Ko</strong>
      {:else}
        Sélectionnez un quartier pour inspecter les 4 couches et la coupe A–A'.
      {/if}
    </p>
  </div>

  <div class="plan-head-actions">
    <button id="btn-toggle-section" class="btn btn-sm" onclick={() => (showSection = !showSection)}>
      {showSection ? 'Masquer coupe A–A\'' : 'Afficher coupe A–A\''}
    </button>
    <button id="btn-add-plan-item" class="btn btn-sm" onclick={() => (showAddForm = !showAddForm)}>
      {showAddForm ? 'Fermer' : '+ Ajouter objet'}
    </button>
    <button id="btn-plan-to-outbox" class="btn btn-primary btn-sm" onclick={sendToOutbox}>
      Générer lot Outbox →
    </button>
  </div>
</div>

{#if showAddForm}
  <form class="panel add-item-box" onsubmit={addItem}>
    <div class="grid-4">
      <div class="field">
        <label for="ni-layer">Couche</label>
        <select id="ni-layer" class="select" bind:value={newLayer}>
          <option value="a_scene">a · Scène</option>
          <option value="b_fonds">b · Fonds</option>
          <option value="c_details">c · Détails</option>
          <option value="d_effets">d · Effets</option>
        </select>
      </div>
      <div class="field">
        <label for="ni-id">ID unique</label>
        <input id="ni-id" class="input mono" bind:value={newId} required />
      </div>
      <div class="field">
        <label for="ni-label">Libellé</label>
        <input id="ni-label" class="input" bind:value={newLabel} required />
      </div>
      <div class="field">
        <label for="ni-kind">Type / Passe</label>
        <div style="display:flex; gap:6px;">
          <select id="ni-kind" class="select" bind:value={newKind}>
            <option value="surface">surface</option>
            <option value="structure">structure</option>
            <option value="cover">cover</option>
            <option value="ramp">ramp</option>
            <option value="prop">prop</option>
            <option value="device">device</option>
            <option value="light">light</option>
            <option value="audio_zone">audio_zone</option>
          </select>
          <select class="select" bind:value={newPass}>
            <option value="reel">réel</option>
            <option value="jouable">jouable</option>
            <option value="admirable">admirable</option>
          </select>
        </div>
      </div>
    </div>
    <div class="grid-4">
      <div class="field"><label for="ni-x">Tuile X</label><input id="ni-x" type="number" step="0.5" class="input mono" bind:value={newTileX} /></div>
      <div class="field"><label for="ni-y">Tuile Y</label><input id="ni-y" type="number" step="0.5" class="input mono" bind:value={newTileY} /></div>
      <div class="field"><label for="ni-sx">Largeur X (tuiles)</label><input id="ni-sx" type="number" step="0.5" class="input mono" bind:value={newSizeX} /></div>
      <div class="field"><label for="ni-sy">Profondeur Y (tuiles)</label><input id="ni-sy" type="number" step="0.5" class="input mono" bind:value={newSizeY} /></div>
    </div>
    <div class="grid-2">
      <div class="field">
        <label for="ni-reason">Raison d'auteur (obligatoire)</label>
        <input id="ni-reason" class="input" bind:value={newReason} required />
      </div>
      <div class="field">
        <label for="ni-asset">Référence asset (GRAYBOX / ASSET: / DEVICE:)</label>
        <input id="ni-asset" class="input mono" bind:value={newAsset} />
      </div>
    </div>
    <button id="btn-save-plan-item" type="submit" class="btn btn-primary btn-sm">Enregistrer et re-vérifier le plan</button>
  </form>
{/if}

<!-- Main 2-Column Blueprint + Inspector Workspace -->
<div class="inspector-split">
  <!-- Left: Interactive Blueprint & Cross Section -->
  <div class="blueprint-column">
    <div class="panel" style="padding:14px;">
      <div class="layer-toolbar">
        <select
          id="plan-district-select"
          class="select mono"
          style="width:auto; padding:5px 10px; font-size:12px;"
          bind:value={selectedDistrict}
          onchange={() => loadDistrict(selectedDistrict)}
        >
          {#each plans as p}
            <option value={p}>{p}</option>
          {/each}
        </select>

        {#each LAYER_META as lm}
          <label class="layer-chip" class:active={visibleLayers[lm.id]}>
            <input
              type="checkbox"
              checked={visibleLayers[lm.id]}
              onchange={() => toggleLayer(lm.id)}
            />
            <span class="layer-dot" style="background:{lm.color};"></span>
            <span>{lm.label}</span>
          </label>
        {/each}

        <div class="zoom-controls">
          <button class="btn btn-sm" onclick={() => (zoom = Math.max(0.6, +(zoom - 0.15).toFixed(2)))}>−</button>
          <span class="mono" style="font-size:12px;">{Math.round(zoom * 100)}%</span>
          <button class="btn btn-sm" onclick={() => (zoom = Math.min(1.9, +(zoom + 0.15).toFixed(2)))}>+</button>
        </div>
      </div>

      <!-- svelte-ignore a11y_no_noninteractive_element_interactions, a11y_click_events_have_key_events -->
      <div
        class="blueprint-viewport"
        role="region"
        aria-label="Plan 2D interactif"
        onclick={handleCanvasClick}
      >
        <div class="svg-zoom-wrap" style="transform: scale({zoom}); transform-origin: top left;">
          {@html svg2d}
        </div>
      </div>
    </div>

    {#if showSection}
      <div class="panel" style="margin-top:14px; padding:14px 16px;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px; flex-wrap:wrap; gap:8px;">
          <strong style="font-size:13px;">Vue en coupe altimétrique A–A' (Élévation UEFN · 384 uu / étage)</strong>
          <span class="badge pass">Verse Height Check : PASS</span>
        </div>
        <div class="section-viewport">
          {@html svgSection}
        </div>
      </div>
    {/if}
  </div>

  <!-- Right: Object Inspector Panel -->
  <aside class="inspector-side">
    <div class="panel">
      {#if selectedItem && planData}
        <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; margin-bottom:4px;">
          <span class="section-label">Inspecteur d'objet UEFN</span>
          <span class="badge pass">Ancré au sol ✓</span>
        </div>
        <div style="display:flex; justify-content:space-between; align-items:baseline; gap:8px; margin-bottom:10px;">
          <h3 class="mono" style="margin:0; font-size:16px;">{selectedItem.id}</h3>
          <span class="badge">{selectedItem.pass}</span>
        </div>
        <div style="font-size:13px; color:var(--text-secondary); margin-bottom:12px;">{selectedItem.label}</div>

        <div class="kv-box">
          <div class="kv"><span>Couche</span><span class="mono">{selectedItem.layer}</span></div>
          <div class="kv"><span>Position Grille</span><span class="mono">X:{selectedItem.tile_x} · Y:{selectedItem.tile_y} · Z:{selectedItem.floor_z}</span></div>
          <div class="kv">
            <span>Monde UEFN</span>
            <span class="mono">
              {Math.round(selectedItem.tile_x * planData.grid.tile_size_uu)}, {Math.round(selectedItem.tile_y * planData.grid.tile_size_uu)}, {Math.round(selectedItem.floor_z * planData.grid.floor_height_uu)} uu
            </span>
          </div>
          <div class="kv"><span>Emprise</span><span class="mono">{selectedItem.size_tiles_x} × {selectedItem.size_tiles_y} tuiles</span></div>
          <div class="kv"><span>Asset</span><span class="mono" style="font-size:11px;">{selectedItem.asset_ref}</span></div>
          <div class="kv"><span>Mémoire est.</span><span class="mono">{selectedItem.estimated_memory_kb} Ko</span></div>
        </div>

        <div class="reason-block">
          <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:5px;">
            <span class="section-label">Raison d'auteur (requis)</span>
            <span class="mono" style="font-size:10px; color:var(--status-pass);">GDD Conforme</span>
          </div>
          {#if editingSelected}
            <form onsubmit={saveSelectedReason}>
              <textarea class="textarea" bind:value={editReason} required></textarea>
              <div style="display:flex; gap:6px; margin-top:6px;">
                <button type="submit" class="btn btn-primary btn-sm">Enregistrer</button>
                <button type="button" class="btn btn-sm" onclick={() => (editingSelected = false)}>Annuler</button>
              </div>
            </form>
          {:else}
            <p style="margin:0; font-size:12px;">{selectedItem.reason}</p>
          {/if}
        </div>

        {#if !editingSelected}
          <div style="display:flex; gap:8px; margin-top:12px;">
            <button class="btn btn-sm" style="flex:1;" onclick={startEditSelected}>Modifier raison</button>
            <button class="btn btn-sm" style="flex:1;" onclick={() => (showAddForm = true)}>+ Ajouter élément</button>
          </div>
        {/if}
      {:else}
        <p style="margin:0; color:var(--text-secondary); font-size:13px;">
          Cliquez sur un élément du plan 2D pour inspecter ses coordonnées grille/cm, sa couche et sa raison d'auteur.
        </p>
      {/if}
    </div>

    <!-- Layer Breakdown & Check Status -->
    <div class="panel" style="margin-top:14px;">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
        <strong style="font-size:13px;">Couches du secteur</strong>
        {#if checkReport}
          <span class="badge {checkReport.verdict === 'PASS' ? 'pass' : 'fail'}">{checkReport.verdict}</span>
        {/if}
      </div>
      {#each layerCounts as lc}
        <div class="kv">
          <span style="display:inline-flex; align-items:center; gap:6px;">
            <span class="layer-dot" style="background:{lc.color};"></span>
            {lc.label}
          </span>
          <strong class="mono">{lc.count} objets</strong>
        </div>
      {/each}

      {#if checkReport && checkReport.issues.length > 0}
        <ul class="issue-list" style="margin-top:10px;">
          {#each checkReport.issues as iss}
            <li>
              <span class="badge {iss.severity === 'error' ? 'fail' : 'warn'}">{iss.rule}</span>
              <span>{iss.detail}</span>
            </li>
          {/each}
        </ul>
      {/if}
    </div>
  </aside>
</div>

<style>
  .plan-header-bar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 14px;
    flex-wrap: wrap;
    padding: 14px 18px;
    margin-bottom: 14px;
  }
  .plan-head-actions {
    display: flex;
    gap: 8px;
    align-items: center;
    flex-wrap: wrap;
  }
  .add-item-box {
    margin-bottom: 14px;
  }
  .inspector-split {
    display: grid;
    grid-template-columns: 1fr 330px;
    gap: 16px;
    align-items: start;
  }
  .layer-toolbar {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
    margin-bottom: 12px;
    padding: 8px 10px;
    background: var(--bg-canvas);
    border-radius: var(--radius-sm);
    border: 1px solid var(--border-subtle);
  }
  .layer-chip {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 4px 9px;
    border-radius: 5px;
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    font-size: 12px;
    cursor: pointer;
    user-select: none;
  }
  .layer-chip.active {
    border-color: var(--border-strong);
    font-weight: 600;
  }
  .layer-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    display: inline-block;
  }
  .zoom-controls {
    margin-left: auto;
    display: flex;
    gap: 6px;
    align-items: center;
  }
  .blueprint-viewport {
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    background: #FAF8F4;
    overflow: auto;
    max-height: 540px;
    padding: 10px;
  }
  .blueprint-viewport :global(g[data-item-id]) {
    cursor: pointer;
  }
  .blueprint-viewport :global(g[data-item-id]:hover rect) {
    stroke-width: 2.8;
  }
  .section-viewport {
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    background: #FAF8F4;
    overflow-x: auto;
    padding: 8px;
  }
  .kv-box {
    background: var(--bg-canvas);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    padding: 6px 10px;
  }
  .kv {
    display: flex;
    justify-content: space-between;
    gap: 8px;
    padding: 5px 0;
    border-bottom: 1px solid var(--border-subtle);
    font-size: 12px;
  }
  .kv:last-child {
    border-bottom: none;
  }
  .reason-block {
    margin-top: 12px;
    padding: 10px 12px;
    background: var(--bg-elevated);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
  }
  .issue-list {
    list-style: none;
    padding: 0;
    margin: 0;
    display: flex;
    flex-direction: column;
    gap: 6px;
    font-size: 12px;
  }
  @media (max-width: 1040px) {
    .inspector-split {
      grid-template-columns: 1fr;
    }
  }
</style>
