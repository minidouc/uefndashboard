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
  let showSection = $state(false);
  let zoom = $state(1);

  let blueprintViewportEl = $state(null);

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
    {
      id: 'a_scene',
      shortLabel: 'Scène',
      label: 'A · Scène jouable',
      hint: 'Sols, murs, rampes et points d’apparition',
      color: 'var(--layer-a)',
      rgb: '0, 255, 194'
    },
    {
      id: 'b_fonds',
      shortLabel: 'Fond',
      label: "B · Décor d'horizon",
      hint: 'Arrière-plan lointain et silhouette',
      color: 'var(--layer-b)',
      rgb: '163, 179, 172'
    },
    {
      id: 'c_details',
      shortLabel: 'Détails',
      label: 'C · Objets & détails',
      hint: 'Mobilier, bornes et habillage',
      color: 'var(--layer-c)',
      rgb: '236, 178, 255'
    },
    {
      id: 'd_effets',
      shortLabel: 'Effets',
      label: 'D · Lumière & effets',
      hint: 'Éclairages, particules et zones audio',
      color: 'var(--layer-d)',
      rgb: '152, 203, 255'
    }
  ];

  const KIND_LABELS = {
    structure: 'Structure',
    surface: 'Surface',
    cover: 'Couverture',
    ramp: 'Rampe',
    prop: 'Décor',
    device: 'Appareil',
    light: 'Lumière',
    audio_zone: 'Zone audio',
    spawn: "Point d'apparition"
  };

  const ISSUE_RULE_LABELS = {
    unique_id: "Doublon d'identifiant",
    reason_required: 'Explication manquante',
    grid_bounds: 'Hors limites du quartier',
    memory_budget: 'Budget mémoire dépassé',
    spawn_required: "Point d'apparition manquant",
    zero_overlap: 'Collision détectée',
    zero_flottant: 'Objet flottant',
    accessibilite: 'Accès à vérifier'
  };

  function formatKind(kind) {
    return KIND_LABELS[kind] || kind || 'Élément';
  }

  function formatRule(rule) {
    return ISSUE_RULE_LABELS[rule] || rule;
  }

  function formatMetersNum(uu) {
    const meters = (Number(uu) || 0) / 100;
    const fixed = Math.abs(meters - Math.round(meters)) < 0.005 ? String(Math.round(meters)) : meters.toFixed(2);
    return fixed.replace('.', ',');
  }

  function formatMeters(uu) {
    return `${formatMetersNum(uu)} m`;
  }

  function findItemById(plan, itemId) {
    if (!plan?.layers || !itemId) return null;
    for (const lm of LAYER_META) {
      const list = plan.layers[lm.id] || [];
      const found = list.find((it) => it.id === itemId);
      if (found) return { ...found, layer: lm.id };
    }
    return null;
  }

  function pickDefaultItem(plan) {
    if (!plan?.layers) return null;
    for (const lm of LAYER_META) {
      const list = plan.layers[lm.id] || [];
      if (list.length > 0) return { ...list[0], layer: lm.id };
    }
    return null;
  }

  async function loadPlans() {
    try {
      const res = await rpc('plan.list');
      plans = res.plans || [];
      if (plans.length > 0 && !plans.includes(selectedDistrict)) {
        selectedDistrict = plans[0];
      }
      if (selectedDistrict) {
        await loadDistrict(selectedDistrict);
      } else {
        planData = null;
        checkReport = null;
        selectedItem = null;
        svg2d = '';
        svgSection = '';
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
      editingSelected = false;
      const existing = selectedItem ? findItemById(planData, selectedItem.id) : null;
      selectedItem = existing || pickDefaultItem(planData);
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

  function selectIssueItem(itemId) {
    if (!itemId || !planData) return;
    const found = findItemById(planData, itemId);
    if (found) {
      selectedItem = found;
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
      notify(`Raison mise à jour sur ${selectedItem.label || selectedItem.id}.`);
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
      const created = findItemById(planData, newId.trim());
      if (created) {
        selectedItem = created;
      }
      await refreshSvg();
      showAddForm = false;
      notify(`Élément '${newLabel.trim() || newId}' ajouté au plan (${checkReport.verdict}).`);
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

  let tileSizeUu = $derived(planData?.grid?.tile_size_uu ?? 512);
  let floorHeightUu = $derived(planData?.grid?.floor_height_uu ?? 384);

  let selectedWorldPos = $derived.by(() => {
    if (!selectedItem || !planData) return null;
    const origin = planData.grid.origin_uu || [0, 0, 0];
    return {
      xUu: Math.round(origin[0] + selectedItem.tile_x * tileSizeUu),
      yUu: Math.round(origin[1] + selectedItem.tile_y * tileSizeUu),
      zUu: Math.round(origin[2] + selectedItem.floor_z * floorHeightUu)
    };
  });

  let selectedDimensions = $derived.by(() => {
    if (!selectedItem || !planData) return null;
    return {
      wUu: Math.round(selectedItem.size_tiles_x * tileSizeUu),
      dUu: Math.round(selectedItem.size_tiles_y * tileSizeUu),
      hUu: Math.round((selectedItem.height_floors || 0) * floorHeightUu)
    };
  });

  $effect(() => {
    const _svg = svg2d;
    const selId = selectedItem?.id;
    if (!blueprintViewportEl) return;
    const groups = blueprintViewportEl.querySelectorAll('g[data-item-id]');
    for (const g of groups) {
      if (selId && g.getAttribute('data-item-id') === selId) {
        g.classList.add('mc-item-selected');
      } else {
        g.classList.remove('mc-item-selected');
      }
    }
  });

  onMount(loadPlans);

  $effect(() => {
    if (activeProject) {
      loadPlans();
    }
  });
</script>

{#if showAddForm}
  <form class="panel add-item-box" onsubmit={addItem}>
    <div class="add-form-head">
      <div>
        <h3 class="add-form-title">Ajouter un élément au quartier</h3>
        <p class="add-form-sub">
          Placez un élément sur la grille en précisant son rôle et sa raison.
        </p>
      </div>
      <span class="badge mono">{formatMeters(tileSizeUu)} / case · {formatMeters(floorHeightUu)} / étage</span>
    </div>

    <div class="add-grid-4">
      <div class="field">
        <label for="ni-layer">Calque de rangement</label>
        <select id="ni-layer" class="select" bind:value={newLayer}>
          {#each LAYER_META as lm}
            <option value={lm.id}>{lm.label}</option>
          {/each}
        </select>
      </div>
      <div class="field">
        <label for="ni-label">Nom visible sur le plan</label>
        <input id="ni-label" class="input" placeholder="Ex. Borne Signalétique" bind:value={newLabel} required />
      </div>
      <div class="field">
        <label for="ni-id">Identifiant technique unique</label>
        <input id="ni-id" class="input mono" placeholder="PROP_NEW_01" bind:value={newId} required />
      </div>
      <div class="field">
        <label for="ni-kind">Rôle gameplay &amp; priorité</label>
        <div class="dual-select">
          <select id="ni-kind" class="select" bind:value={newKind}>
            <option value="surface">Surface (sol / dalle)</option>
            <option value="structure">Structure (mur / bâtiment)</option>
            <option value="cover">Couverture (abri)</option>
            <option value="ramp">Rampe (accès)</option>
            <option value="prop">Décor (objet)</option>
            <option value="device">Appareil (gameplay)</option>
            <option value="light">Lumière</option>
            <option value="audio_zone">Zone audio</option>
            <option value="spawn">Point d'apparition</option>
          </select>
          <select id="ni-pass" class="select" aria-label="Niveau de priorité" bind:value={newPass}>
            <option value="reel">Essentiel (Réel)</option>
            <option value="jouable">Jouable</option>
            <option value="admirable">Finition (Admirable)</option>
          </select>
        </div>
      </div>
    </div>

    <div class="add-grid-6">
      <div class="field">
        <label for="ni-x">Position X (cases)</label>
        <input id="ni-x" type="number" step="0.5" class="input mono" bind:value={newTileX} />
        <span class="field-metric">{formatMeters(Number(newTileX) * tileSizeUu)}</span>
      </div>
      <div class="field">
        <label for="ni-y">Position Y (cases)</label>
        <input id="ni-y" type="number" step="0.5" class="input mono" bind:value={newTileY} />
        <span class="field-metric">{formatMeters(Number(newTileY) * tileSizeUu)}</span>
      </div>
      <div class="field">
        <label for="ni-z">Hauteur départ (étages)</label>
        <input id="ni-z" type="number" step="0.5" class="input mono" bind:value={newFloorZ} />
        <span class="field-metric">{formatMeters(Number(newFloorZ) * floorHeightUu)}</span>
      </div>
      <div class="field">
        <label for="ni-sx">Largeur X (cases)</label>
        <input id="ni-sx" type="number" min="0.25" step="0.5" class="input mono" bind:value={newSizeX} />
        <span class="field-metric">{formatMeters(Number(newSizeX) * tileSizeUu)}</span>
      </div>
      <div class="field">
        <label for="ni-sy">Profondeur Y (cases)</label>
        <input id="ni-sy" type="number" min="0.25" step="0.5" class="input mono" bind:value={newSizeY} />
        <span class="field-metric">{formatMeters(Number(newSizeY) * tileSizeUu)}</span>
      </div>
      <div class="field">
        <label for="ni-hf">Hauteur Z (étages)</label>
        <input id="ni-hf" type="number" min="0.25" step="0.25" class="input mono" bind:value={newHeightF} />
        <span class="field-metric">{formatMeters(Number(newHeightF) * floorHeightUu)}</span>
      </div>
    </div>

    <div class="add-grid-2">
      <div class="field">
        <label for="ni-reason">Raison (obligatoire)</label>
        <input
          id="ni-reason"
          class="input"
          placeholder="Expliquez son utilité pour la lisibilité, le combat ou l'ambiance..."
          bind:value={newReason}
          required
        />
      </div>
      <div class="field">
        <label for="ni-asset">Référence d'objet 3D (GRAYBOX / ASSET: / DEVICE:)</label>
        <input id="ni-asset" class="input mono" bind:value={newAsset} />
      </div>
    </div>

    <div class="add-form-actions">
      <button id="btn-save-plan-item" type="submit" class="btn btn-primary btn-sm">
        Enregistrer et vérifier la géométrie
      </button>
      <button type="button" class="btn btn-ghost btn-sm" onclick={() => (showAddForm = false)}>
        Annuler
      </button>
    </div>
  </form>
{/if}

<!-- Main 2-Column Blueprint + Compact 280px Inspector Workspace -->
<div class="inspector-split">
  <!-- Left: Unified Toolbar + Interactive Blueprint & Optional Cross Section -->
  <div class="blueprint-column">
    <div class="panel canvas-panel">
      <div class="plan-toolbar">
        <select
          id="plan-district-select"
          class="district-select mono"
          aria-label="Sélectionner un quartier"
          bind:value={selectedDistrict}
          onchange={() => loadDistrict(selectedDistrict)}
          disabled={plans.length === 0}
        >
          {#if plans.length === 0}
            <option value="">Aucun quartier</option>
          {:else}
            {#each plans as p}
              <option value={p}>{p}</option>
            {/each}
          {/if}
        </select>

        <div class="layer-pills-group" role="group" aria-label="Calques du plan">
          {#each LAYER_META as lm}
            <label
              class="layer-chip"
              class:active={visibleLayers[lm.id]}
              style="--chip-color: {lm.color}; --chip-rgb: {lm.rgb};"
              title={lm.hint}
            >
              <input
                type="checkbox"
                checked={visibleLayers[lm.id]}
                onchange={() => toggleLayer(lm.id)}
              />
              <span class="layer-dot"></span>
              <span>{lm.shortLabel}</span>
            </label>
          {/each}
        </div>

        {#if checkReport}
          <span
            class="badge {checkReport.verdict === 'PASS' ? 'pass' : 'fail'}"
            title={checkReport.issues.length > 0 ? `${checkReport.issues.length} point(s) à vérifier` : 'Plan conforme'}
          >
            {checkReport.verdict === 'PASS' ? '✓ Plan valide' : '⚠ À corriger'}
          </span>
        {/if}

        <div class="zoom-controls" role="group" aria-label="Zoom du plan">
          <button
            type="button"
            class="zoom-seg-btn"
            aria-label="Dézoomer"
            onclick={() => (zoom = Math.max(0.6, +(zoom - 0.15).toFixed(2)))}
          >
            −
          </button>
          <button
            type="button"
            class="zoom-seg-btn zoom-readout mono"
            aria-label="Réinitialiser le zoom à 100%"
            title="Réinitialiser à 100%"
            onclick={() => (zoom = 1)}
          >
            {Math.round(zoom * 100)}%
          </button>
          <button
            type="button"
            class="zoom-seg-btn"
            aria-label="Zoomer"
            onclick={() => (zoom = Math.min(2, +(zoom + 0.15).toFixed(2)))}
          >
            +
          </button>
        </div>

        <div class="toolbar-actions">
          <button
            id="btn-toggle-section"
            type="button"
            class="btn btn-sm toolbar-btn"
            class:is-on={showSection}
            aria-pressed={showSection}
            onclick={() => (showSection = !showSection)}
          >
            Coupe A–A'
          </button>
          <button
            id="btn-add-plan-item"
            type="button"
            class="btn btn-sm toolbar-btn"
            class:is-on={showAddForm}
            aria-expanded={showAddForm}
            onclick={() => (showAddForm = !showAddForm)}
            disabled={!selectedDistrict}
          >
            + Objet
          </button>
          <button
            id="btn-plan-to-outbox"
            type="button"
            class="btn btn-primary btn-sm toolbar-btn"
            onclick={sendToOutbox}
            disabled={!selectedDistrict}
          >
            Envoyer UEFN →
          </button>
        </div>
      </div>

      <!-- svelte-ignore a11y_no_noninteractive_element_interactions, a11y_click_events_have_key_events -->
      <div
        bind:this={blueprintViewportEl}
        class="blueprint-viewport"
        class:fit-mode={zoom === 1}
        role="region"
        aria-label="Plan 2D interactif du quartier"
        onclick={handleCanvasClick}
      >
        {#if svg2d}
          <div class="svg-zoom-wrap" style={zoom !== 1 ? `transform: scale(${zoom}); transform-origin: top left;` : ''}>
            {@html svg2d}
          </div>
        {:else}
          <div class="viewport-empty">
            Aucun plan 2D chargé pour ce projet. Sélectionnez un quartier ci-dessus.
          </div>
        {/if}
      </div>
    </div>

    {#if showSection}
      <div class="panel canvas-panel" style="margin-top:12px;">
        <div class="section-head">
          <strong class="section-title">Coupe altimétrique A–A'</strong>
          <span class="badge mono">{formatMeters(floorHeightUu)} / étage</span>
        </div>
        <div class="section-viewport">
          {#if svgSection}
            {@html svgSection}
          {:else}
            <div class="viewport-empty">Aucune coupe disponible pour ce quartier.</div>
          {/if}
        </div>
      </div>
    {/if}
  </div>

  <!-- Right: Clean 280px Object Inspector -->
  <aside class="inspector-side">
    <div class="panel inspector-card">
      {#if selectedItem && planData}
        <div class="inspector-head">
          <h3 class="inspector-item-name">{selectedItem.label || selectedItem.id}</h3>
          <span class="badge accent">{formatKind(selectedItem.kind)}</span>
        </div>

        {#if selectedDimensions}
          <div class="inspector-size-row">
            <span class="inspector-field-label">Taille</span>
            <strong class="mono inspector-size-val">
              {formatMetersNum(selectedDimensions.wUu)} × {formatMetersNum(selectedDimensions.dUu)} m
            </strong>
          </div>
        {/if}

        <div class="reason-block">
          <div class="reason-head">
            <span class="inspector-field-label">Raison</span>
            {#if !editingSelected}
              <button type="button" class="btn-link" onclick={startEditSelected}>
                Modifier
              </button>
            {/if}
          </div>

          {#if editingSelected}
            <form onsubmit={saveSelectedReason}>
              <textarea
                class="textarea reason-textarea"
                aria-label="Raison de l'élément"
                bind:value={editReason}
                required
              ></textarea>
              <div class="reason-actions">
                <button type="submit" class="btn btn-primary btn-sm">Enregistrer</button>
                <button type="button" class="btn btn-sm" onclick={() => (editingSelected = false)}>
                  Annuler
                </button>
              </div>
            </form>
          {:else}
            <button
              type="button"
              class="reason-click-box"
              onclick={startEditSelected}
              title="Cliquer pour modifier"
            >
              {selectedItem.reason || 'Aucune explication renseignée.'}
            </button>
          {/if}
        </div>

        <details class="details-disclosure uefn-disclosure">
          <summary>Coordonnées UEFN</summary>
          <div class="kv-box">
            <div class="kv">
              <span class="kv-label">Case X/Y</span>
              <span class="kv-val mono">{selectedItem.tile_x} × {selectedItem.tile_y} · Ét. {selectedItem.floor_z}</span>
            </div>
            {#if selectedWorldPos}
              <div class="kv">
                <span class="kv-label">Position uu</span>
                <span class="kv-val mono">{selectedWorldPos.xUu}, {selectedWorldPos.yUu}, {selectedWorldPos.zUu}</span>
              </div>
            {/if}
            {#if selectedDimensions}
              <div class="kv">
                <span class="kv-label">Hauteur uu</span>
                <span class="kv-val mono">{selectedDimensions.hUu} uu</span>
              </div>
            {/if}
            <div class="kv">
              <span class="kv-label">Asset ref</span>
              <span class="kv-val mono asset-ref">{selectedItem.asset_ref}</span>
            </div>
            <div class="kv">
              <span class="kv-label">Mémoire Ko</span>
              <span class="kv-val mono">{selectedItem.estimated_memory_kb} Ko</span>
            </div>
          </div>
        </details>
      {:else}
        <p class="inspector-empty-msg">
          Cliquez sur un élément du plan pour voir ses détails.
        </p>
      {/if}
    </div>

    {#if checkReport?.issues?.length > 0}
      <div class="panel issues-compact-card">
        <div class="issues-compact-head">
          <span class="badge fail">⚠ {checkReport.issues.length} alerte{checkReport.issues.length > 1 ? 's' : ''}</span>
        </div>
        <ul class="issue-list">
          {#each checkReport.issues as iss}
            <li class="issue-row">
              <div class="issue-row-top">
                <span class="badge {iss.severity === 'error' ? 'fail' : 'warn'}">
                  {formatRule(iss.rule)}
                </span>
                {#if iss.item_id}
                  <button
                    type="button"
                    class="btn-link mono"
                    onclick={() => selectIssueItem(iss.item_id)}
                  >
                    {iss.item_id}
                  </button>
                {/if}
              </div>
              <span class="issue-detail">{iss.detail}</span>
            </li>
          {/each}
        </ul>
      </div>
    {/if}
  </aside>
</div>

<style>
  /* Add Item Form */
  .add-item-box {
    margin-bottom: 12px;
    background: var(--bg-surface);
    border-color: var(--border-strong);
  }

  .add-form-head {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 12px;
    flex-wrap: wrap;
    margin-bottom: 14px;
    padding-bottom: 10px;
    border-bottom: 1px solid var(--border-subtle);
  }

  .add-form-title {
    margin: 0;
    font-size: 15px;
    font-weight: 700;
    color: var(--text-primary);
  }

  .add-form-sub {
    margin: 2px 0 0;
    font-size: 13px;
    color: var(--text-secondary);
  }

  .add-grid-4 {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 12px;
  }

  .add-grid-6 {
    display: grid;
    grid-template-columns: repeat(6, minmax(0, 1fr));
    gap: 12px;
  }

  .add-grid-2 {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 12px;
  }

  .add-item-box .input,
  .add-item-box .select {
    background: var(--bg-elevated);
    border-color: var(--border-subtle);
    font-family: var(--font-sans);
    font-size: 13px;
  }

  .add-item-box .input.mono {
    font-family: var(--font-mono);
    font-size: 12px;
  }

  .add-item-box .field label {
    font-family: var(--font-sans);
    font-size: 12px;
    color: var(--text-secondary);
  }

  .dual-select {
    display: flex;
    gap: 6px;
  }

  .field-metric {
    font-family: var(--font-mono);
    font-size: 11px;
    color: var(--accent);
    padding-left: 4px;
  }

  .add-form-actions {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-top: 6px;
  }

  /* Main Workspace: Max Canvas + 280px Inspector */
  .inspector-split {
    display: grid;
    grid-template-columns: minmax(0, 1fr) 280px;
    gap: 14px;
    align-items: start;
  }

  .canvas-panel {
    padding: 12px;
    background: var(--bg-surface);
  }

  /* Single Compact Toolbar */
  .plan-toolbar {
    display: flex;
    align-items: center;
    gap: 6px;
    flex-wrap: wrap;
    margin-bottom: 10px;
    padding: 6px 8px;
    background: #0D0F0E;
    border-radius: var(--radius-md);
    border: 1px solid var(--border-subtle);
  }

  .district-select {
    background: var(--bg-surface);
    color: var(--accent);
    border: 1px solid var(--border-strong);
    border-radius: var(--radius-pill);
    padding: 5px 10px;
    font-size: 12px;
    font-weight: 700;
    cursor: pointer;
    max-width: 150px;
  }

  .district-select:focus {
    outline: none;
    border-color: var(--accent);
  }

  .layer-pills-group {
    display: flex;
    align-items: center;
    gap: 4px;
    flex-wrap: wrap;
  }

  .layer-chip {
    position: relative;
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 4px 9px;
    border-radius: var(--radius-pill);
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    color: var(--text-secondary);
    font-size: 12px;
    font-weight: 500;
    cursor: pointer;
    user-select: none;
    transition: border-color 0.14s ease, background 0.14s ease, color 0.14s ease;
  }

  .layer-chip input {
    position: absolute;
    opacity: 0;
    width: 1px;
    height: 1px;
    margin: 0;
    pointer-events: none;
  }

  .layer-chip:has(input:focus-visible) {
    outline: 2px solid var(--accent);
    outline-offset: 2px;
  }

  .layer-chip.active {
    background: rgba(var(--chip-rgb), 0.12);
    border-color: var(--chip-color);
    color: var(--text-primary);
    font-weight: 600;
  }

  .layer-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: var(--chip-color, var(--accent));
    display: inline-block;
    flex-shrink: 0;
  }

  .zoom-controls {
    display: inline-flex;
    align-items: center;
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-pill);
    padding: 2px;
    gap: 1px;
  }

  .zoom-seg-btn {
    border: none;
    background: transparent;
    color: var(--text-secondary);
    font-size: 12px;
    font-weight: 600;
    padding: 3px 7px;
    border-radius: var(--radius-pill);
    cursor: pointer;
    line-height: 1.2;
    transition: color 0.12s ease, background 0.12s ease;
  }

  .zoom-seg-btn:hover {
    color: var(--text-primary);
    background: var(--bg-elevated);
  }

  .zoom-readout {
    font-size: 11px;
    color: var(--text-primary);
    min-width: 40px;
    text-align: center;
  }

  .toolbar-actions {
    margin-left: auto;
    display: inline-flex;
    align-items: center;
    gap: 5px;
    flex-wrap: wrap;
  }

  .toolbar-btn {
    padding: 5px 10px;
    font-size: 12px;
  }

  .toolbar-btn.is-on {
    border-color: var(--accent);
    background: var(--accent-soft);
    color: var(--accent);
  }

  /* Obsidian Blueprint & Section Viewports */
  .blueprint-viewport {
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    background: #0D0F0E;
    overflow: auto;
    max-height: calc(100vh - 250px);
    min-height: 440px;
    padding: 10px;
  }

  .blueprint-viewport.fit-mode {
    display: flex;
    align-items: center;
    justify-content: center;
  }

  .svg-zoom-wrap {
    display: inline-block;
    min-width: 100%;
  }

  .blueprint-viewport.fit-mode .svg-zoom-wrap {
    display: flex;
    justify-content: center;
    width: 100%;
  }

  .blueprint-viewport :global(svg),
  .section-viewport :global(svg) {
    display: block;
  }

  .blueprint-viewport.fit-mode :global(svg.mc-blueprint-svg) {
    max-width: 100%;
    max-height: calc(100vh - 280px);
    width: auto;
    height: auto;
  }

  /* Override backend SVG light defaults to Obsidian & Mint contrast */
  .blueprint-viewport :global(svg.mc-blueprint-svg > rect[width="100%"]) {
    fill: #0D0F0E;
  }

  .blueprint-viewport :global(svg.mc-blueprint-svg > line:not([stroke-dasharray])) {
    stroke: #1B211E;
  }

  .blueprint-viewport :global(svg.mc-blueprint-svg > line[stroke$="C0"]) {
    stroke: #2D3732;
  }

  .blueprint-viewport :global(svg.mc-blueprint-svg > text[text-anchor]) {
    fill: #8FA39B;
    font-family: var(--font-mono);
  }

  .blueprint-viewport :global(svg.mc-blueprint-svg g[data-layer="b_fonds"] rect) {
    fill: rgba(131, 149, 140, 0.18);
    stroke: var(--layer-b, #A3B3AC);
  }

  .blueprint-viewport :global(svg.mc-blueprint-svg g[data-layer="a_scene"] rect) {
    fill: rgba(0, 255, 194, 0.14);
    stroke: var(--layer-a, #00FFC2);
  }

  .blueprint-viewport :global(svg.mc-blueprint-svg g[data-layer="c_details"] rect) {
    fill: rgba(236, 178, 255, 0.16);
    stroke: var(--layer-c, #ECB2FF);
  }

  .blueprint-viewport :global(svg.mc-blueprint-svg g[data-layer="d_effets"] rect) {
    fill: rgba(152, 203, 255, 0.16);
    stroke: var(--layer-d, #98CBFF);
  }

  .blueprint-viewport :global(svg.mc-blueprint-svg g[data-item-id]) {
    cursor: pointer;
    transition: opacity 0.12s ease;
  }

  .blueprint-viewport :global(svg.mc-blueprint-svg g[data-item-id] text) {
    fill: #F2F5F3;
    font-family: var(--font-sans);
    font-weight: 600;
    paint-order: stroke;
    stroke: #0D0F0E;
    stroke-width: 2.8px;
    stroke-linejoin: round;
  }

  .blueprint-viewport :global(svg.mc-blueprint-svg g[data-item-id]:hover rect) {
    stroke-width: 2.8;
    filter: brightness(1.18);
  }

  .blueprint-viewport :global(svg.mc-blueprint-svg g[data-item-id].mc-item-selected rect) {
    stroke-width: 3.2;
    filter: drop-shadow(0 0 8px rgba(0, 255, 194, 0.45));
  }

  .blueprint-viewport :global(svg.mc-blueprint-svg > line[stroke-dasharray="6 4"]) {
    stroke: var(--status-warn, #F5B841);
    stroke-width: 1.8;
  }

  .blueprint-viewport :global(svg.mc-blueprint-svg > text:not([text-anchor])) {
    fill: var(--status-warn, #F5B841);
    font-family: var(--font-mono);
    font-weight: 700;
  }

  .section-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 8px;
    gap: 8px;
  }

  .section-title {
    font-size: 13px;
    font-weight: 700;
    color: var(--text-primary);
  }

  .section-viewport {
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    background: #0D0F0E;
    overflow-x: auto;
    padding: 10px 12px;
  }

  .section-viewport :global(svg.mc-section-svg > rect[width="100%"]) {
    fill: #0D0F0E;
  }

  .section-viewport :global(svg.mc-section-svg > line[stroke-width="2"]) {
    stroke: var(--accent, #00FFC2);
  }

  .section-viewport :global(svg.mc-section-svg > line[stroke-width="1"]) {
    stroke: #222926;
  }

  .section-viewport :global(svg.mc-section-svg > text[text-anchor="end"]) {
    fill: #8FA39B;
    font-family: var(--font-mono);
  }

  .section-viewport :global(svg.mc-section-svg > rect[rx="2"]) {
    fill: rgba(0, 255, 194, 0.14);
    stroke: var(--accent, #00FFC2);
  }

  .section-viewport :global(svg.mc-section-svg > text:not([text-anchor])) {
    fill: #F2F5F3;
    font-family: var(--font-sans);
    font-weight: 600;
    paint-order: stroke;
    stroke: #0D0F0E;
    stroke-width: 2.8px;
    stroke-linejoin: round;
  }

  .viewport-empty {
    padding: 36px 20px;
    text-align: center;
    color: var(--text-secondary);
    font-size: 13px;
  }

  /* Right 280px Inspector Panel */
  .inspector-side {
    display: flex;
    flex-direction: column;
    gap: 12px;
  }

  .inspector-card,
  .issues-compact-card {
    padding: 16px;
    background: var(--bg-surface);
    border-color: var(--border-subtle);
  }

  .inspector-head {
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    gap: 6px;
    margin-bottom: 14px;
  }

  .inspector-item-name {
    margin: 0;
    font-size: 16px;
    font-weight: 700;
    color: var(--text-primary);
    line-height: 1.3;
  }

  .inspector-field-label {
    font-size: 12px;
    font-weight: 600;
    color: var(--text-secondary);
  }

  .inspector-size-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    padding: 9px 12px;
    background: #0D0F0E;
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    margin-bottom: 12px;
  }

  .inspector-size-val {
    font-size: 13px;
    color: var(--text-primary);
  }

  .reason-block {
    margin-bottom: 12px;
  }

  .reason-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    margin-bottom: 6px;
  }

  .reason-click-box {
    width: 100%;
    text-align: left;
    padding: 10px 12px;
    background: var(--bg-elevated);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    color: var(--text-primary);
    font-size: 13px;
    line-height: 1.45;
    cursor: pointer;
    transition: border-color 0.14s ease;
  }

  .reason-click-box:hover {
    border-color: var(--accent);
  }

  .reason-textarea {
    background: #0D0F0E;
    border-color: var(--border-subtle);
    font-family: var(--font-sans);
    font-size: 13px;
    min-height: 76px;
  }

  .reason-actions {
    display: flex;
    gap: 6px;
    margin-top: 8px;
  }

  .btn-link {
    background: transparent;
    border: none;
    padding: 0;
    color: var(--accent);
    font-size: 11px;
    font-weight: 600;
    cursor: pointer;
    text-decoration: underline;
    text-underline-offset: 3px;
  }

  .btn-link:hover {
    color: var(--accent-hover);
  }

  .uefn-disclosure {
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    background: #0D0F0E;
    padding: 8px 10px;
  }

  .uefn-disclosure summary {
    cursor: pointer;
    font-size: 12px;
    font-weight: 600;
    color: var(--text-secondary);
    user-select: none;
  }

  .uefn-disclosure summary:hover {
    color: var(--text-primary);
  }

  .kv-box {
    margin-top: 8px;
    padding-top: 6px;
    border-top: 1px solid var(--border-subtle);
  }

  .kv {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    gap: 8px;
    padding: 5px 0;
    border-bottom: 1px solid #1C201E;
    font-size: 11px;
  }

  .kv:last-child {
    border-bottom: none;
  }

  .kv-label {
    color: var(--text-secondary);
    flex-shrink: 0;
  }

  .kv-val {
    text-align: right;
    color: var(--text-primary);
  }

  .asset-ref {
    font-size: 10px;
    word-break: break-all;
  }

  .inspector-empty-msg {
    margin: 0;
    color: var(--text-secondary);
    font-size: 13px;
    line-height: 1.5;
  }

  /* Compact Error Alerts Block (only rendered when issues > 0) */
  .issues-compact-head {
    margin-bottom: 8px;
  }

  .issue-list {
    list-style: none;
    padding: 0;
    margin: 0;
    display: flex;
    flex-direction: column;
    gap: 6px;
  }

  .issue-row {
    background: var(--bg-elevated);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    padding: 8px 10px;
    display: flex;
    flex-direction: column;
    gap: 4px;
  }

  .issue-row-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 6px;
    flex-wrap: wrap;
  }

  .issue-detail {
    font-size: 12px;
    color: var(--text-primary);
    line-height: 1.35;
  }

  @media (max-width: 1120px) {
    .inspector-split {
      grid-template-columns: 1fr;
    }
    .add-grid-4,
    .add-grid-6 {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
  }

  @media (max-width: 680px) {
    .add-grid-4,
    .add-grid-6,
    .add-grid-2 {
      grid-template-columns: 1fr;
    }
  }
</style>
