<script>
  import { rpc } from '../lib/rpc.js';
  import {
    STUDIO_STAGES,
    FALLBACK_PHASES,
    getPhaseGuide,
    formatMetersCompact
  } from '../lib/studioData.js';
  import PlanInspector from './PlanInspector.svelte';

  let {
    pipelineData,
    activeProject,
    selectedPhaseId,
    deliverables,
    onSelectPhase,
    onEditDeliverable,
    onQuickValidateDeliverable,
    onAddDeliverable,
    onOpenTechDrawer,
    onRefresh,
    notify
  } = $props();

  let sheetFilter = $state('all');
  let showGateDialog = $state(false);
  let gateCitation = $state('');
  let gateScope = $state('');
  let busy = $state(false);
  let importInputEl = $state(null);

  let state = $derived(pipelineData?.state);
  let phases = $derived(pipelineData?.phases?.length ? pipelineData.phases : FALLBACK_PHASES);
  let activePhase = $derived(
    phases.find((p) => p.id === selectedPhaseId) ||
      phases.find((p) => p.id === state?.phase) ||
      phases[0]
  );
  let currentProjectPhaseIdx = $derived(
    Math.max(0, phases.findIndex((p) => p.id === state?.phase))
  );
  let activePhaseIdx = $derived(
    Math.max(0, phases.findIndex((p) => p.id === activePhase?.id))
  );
  let nextPhase = $derived(phases[activePhaseIdx + 1] || null);
  let guide = $derived(getPhaseGuide(activePhase));

  let isPhase2A = $derived(guide.code === '2A');
  let isPhase2BPlus = $derived(guide.code === '2B+');

  let stepDeliverables = $derived(
    deliverables.filter((d) => d.phaseCode === guide.code)
  );

  let filteredSheets = $derived(
    sheetFilter === 'all'
      ? stepDeliverables
      : stepDeliverables.filter((d) => d.sheetCategory === sheetFilter)
  );

  function openValidateStep() {
    gateScope = `Phase ${guide.code} — ${guide.shortLabel}`;
    gateCitation = `Validé par l'auteur à l'étape ${guide.code} (${guide.shortLabel}), prêt à continuer.`;
    showGateDialog = true;
  }

  async function confirmStepAndContinue(e) {
    e.preventDefault();
    if (gateCitation.trim().length < 3) {
      notify('La citation humaine est obligatoire pour valider une étape.', true);
      return;
    }
    busy = true;
    try {
      const gatesToApprove = activePhase?.required_gates?.length
        ? activePhase.required_gates
        : guide.gateId
          ? [guide.gateId]
          : [];

      for (const g of gatesToApprove) {
        if (!state?.gates?.[g]) {
          await rpc('pipeline.approve_gate', {
            gate: g,
            citation: gateCitation.trim(),
            scope: gateScope.trim() || null
          });
        }
      }

      if (nextPhase) {
        try {
          await rpc('pipeline.advance', { target_phase: nextPhase.id });
          onSelectPhase(nextPhase.id);
          notify(`Étape ${guide.code} validée — passage à l'étape ${nextPhase.code}.`);
        } catch (advErr) {
          notify(`Porte validée. Transition Rust : ${advErr.message}`, true);
        }
      } else {
        notify(`Étape ${guide.code} validée et journalisée.`);
      }
      showGateDialog = false;
      await onRefresh();
    } catch (err) {
      notify(err.message, true);
    } finally {
      busy = false;
    }
  }

  function handleImportSheet(e) {
    const file = e.target.files?.[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      const cleanName = file.name.replace(/\.[^.]+$/, '');
      onAddDeliverable({
        id: `custom_${Date.now()}`,
        phaseCode: guide.code,
        galleryType: isPhase2BPlus ? 'feuilles' : 'textes',
        sheetCategory: isPhase2BPlus ? 'objets_heros' : null,
        title: cleanName,
        subtitle: `Import local · ${file.name}`,
        path: `deliverables/imports/${file.name}`,
        version: 'v1',
        updatedAt: new Date().toISOString().slice(0, 10),
        status: 'validated',
        critiqueStatus: 'PASS',
        critiqueScore: 'IMPORT HUMAIN',
        critiqueNote: 'Fichier fourni directement par le créateur.',
        dimensions: { l: 512, p: 512, h: 384 },
        swatches: ['#00FFC2', '#151716', '#ECB2FF'],
        notes: 'Importé manuellement depuis le poste local.',
        prompt: 'Création manuelle (hors générateur IA).',
        previewKind: 'ortho_torii',
        customImageUrl: String(reader.result)
      });
      notify(`Fichier « ${cleanName} » importé dans l'étape ${guide.code}.`);
    };
    reader.readAsDataURL(file);
    e.target.value = '';
  }
</script>

<!-- 1. Compact 1-Line Phase Stepper (NO horizontal scrollbar) -->
<nav class="stepper-bar" aria-label="Phases du projet UEFN">
  {#each STUDIO_STAGES as stage, sIdx}
    {@const stagePhases = phases.filter((p) => p.stage === stage.id)}
    <div class="stepper-group" title={stage.title}>
      {#each stagePhases as ph}
        {@const idx = phases.findIndex((x) => x.id === ph.id)}
        {@const isSelected = ph.id === activePhase?.id}
        {@const isDone = idx < currentProjectPhaseIdx}
        {@const g = getPhaseGuide(ph)}
        <button
          type="button"
          id="step-pill-{ph.id}"
          class="step-pill"
          class:selected={isSelected}
          class:done={isDone && !isSelected}
          aria-current={isSelected ? 'step' : undefined}
          title="{ph.code} · {g.shortLabel}"
          onclick={() => onSelectPhase(ph.id)}
        >
          {#if isSelected}
            <span class="mono">{ph.code}</span>
            <span>· {g.shortLabel}</span>
          {:else}
            <span class="mono">{ph.code}</span>
            {#if isDone}
              <span class="step-ok">✓</span>
            {/if}
          {/if}
        </button>
      {/each}
    </div>
    {#if sIdx < STUDIO_STAGES.length - 1}
      <span class="stepper-sep" aria-hidden="true">·</span>
    {/if}
  {/each}
</nav>

<!-- 2. Clean 1-Line Objective Bar -->
<section class="goal-bar">
  <div class="goal-text">
    <h2 class="goal-title">Étape {guide.code} · {guide.shortLabel}</h2>
    <p class="goal-desc">{guide.expectedFromYou}</p>
  </div>
  <button
    type="button"
    id="btn-validate-step"
    class="btn btn-primary"
    onclick={openValidateStep}
    disabled={busy}
  >
    Valider l'étape →
  </button>
</section>

<!-- Inline Human Validation Confirmation -->
{#if showGateDialog}
  <form class="panel gate-confirm-panel" onsubmit={confirmStepAndContinue}>
    <div class="panel-header" style="margin-bottom:10px;">
      <div>
        <h3 class="panel-title">Validation — Étape {guide.code} ({guide.shortLabel})</h3>
        <p class="panel-subtitle">Décision enregistrée avant de passer à la suite.</p>
      </div>
      <button type="button" class="btn btn-ghost btn-sm" onclick={() => (showGateDialog = false)}>Annuler</button>
    </div>
    <div class="grid-2">
      <div class="field">
        <label for="step-gate-citation">Note de validation</label>
        <input id="step-gate-citation" class="input" bind:value={gateCitation} required />
      </div>
      <div class="field">
        <label for="step-gate-scope">Périmètre (optionnel)</label>
        <input id="step-gate-scope" class="input" bind:value={gateScope} />
      </div>
    </div>
    <div style="display:flex; gap:8px; justify-content:flex-end;">
      <button type="button" class="btn btn-sm" onclick={() => (showGateDialog = false)}>Fermer</button>
      <button type="submit" class="btn btn-pass btn-sm" disabled={busy}>
        {busy ? 'Validation...' : 'Signer & Continuer →'}
      </button>
    </div>
  </form>
{/if}

<!-- 3. Step-Specific Workspace -->
{#if isPhase2A}
  <PlanInspector {activeProject} {notify} />
{:else if isPhase2BPlus}
  <!-- Phase 2B+ Design Sheets Toolbar (Simple filters + Import only) -->
  <div class="sheets-toolbar">
    <div class="filter-pills" role="tablist" aria-label="Filtrer les planches 3D">
      <button
        type="button"
        role="tab"
        aria-selected={sheetFilter === 'all'}
        class="f-pill"
        class:active={sheetFilter === 'all'}
        onclick={() => (sheetFilter = 'all')}
      >
        Tout ({stepDeliverables.length})
      </button>
      <button
        type="button"
        role="tab"
        aria-selected={sheetFilter === 'personnages'}
        class="f-pill"
        class:active={sheetFilter === 'personnages'}
        onclick={() => (sheetFilter = 'personnages')}
      >
        Personnages ({stepDeliverables.filter((d) => d.sheetCategory === 'personnages').length})
      </button>
      <button
        type="button"
        role="tab"
        aria-selected={sheetFilter === 'objets_heros'}
        class="f-pill"
        class:active={sheetFilter === 'objets_heros'}
        onclick={() => (sheetFilter = 'objets_heros')}
      >
        Objets 3D ({stepDeliverables.filter((d) => d.sheetCategory === 'objets_heros').length})
      </button>
      <button
        type="button"
        role="tab"
        aria-selected={sheetFilter === 'interface_hud'}
        class="f-pill"
        class:active={sheetFilter === 'interface_hud'}
        onclick={() => (sheetFilter = 'interface_hud')}
      >
        HUD ({stepDeliverables.filter((d) => d.sheetCategory === 'interface_hud').length})
      </button>
    </div>

    <div class="toolbar-right">
      <input
        bind:this={importInputEl}
        type="file"
        accept="image/*,.svg,.png,.webp"
        aria-label="Importer une planche"
        tabindex="-1"
        style="display:none;"
        onchange={handleImportSheet}
      />
      <button type="button" class="btn btn-sm" onclick={() => importInputEl?.click()}>+ Importer</button>
    </div>
  </div>

  <!-- Clean 2B+ Sheet Cards -->
  <div class="sheets-grid">
    {#each filteredSheets as sheet}
      {@const dimMeters = formatMetersCompact(sheet.dimensions, sheet.sheetCategory)}
      {@const gridId = `sg-${sheet.id}`}
      {@const isValid = sheet.status === 'locked' || sheet.status === 'validated'}
      <article class="sheet-card">
        <button type="button" class="sheet-card-trigger" onclick={() => onEditDeliverable(sheet)}>
          <div class="sheet-card-head">
            <div class="sheet-title-wrap">
              <h3>{sheet.title}</h3>
              {#if dimMeters}
                <span class="mono sheet-dim">{dimMeters}</span>
              {/if}
            </div>
            <span class="badge {isValid ? 'pass' : 'warn'}">
              {isValid ? 'Validé ✓' : 'À vérifier'}
            </span>
          </div>

          <div class="sheet-visual">
            {#if sheet.customImageUrl}
              <img src={sheet.customImageUrl} alt={sheet.title} class="sheet-custom-img" />
            {:else}
              <svg viewBox="0 0 520 170" class="sheet-svg" aria-label={sheet.title}>
                <defs>
                  <pattern id={gridId} width="20" height="20" patternUnits="userSpaceOnUse">
                    <path d="M 20 0 L 0 0 0 20" fill="none" stroke="rgba(0, 255, 194, 0.06)" stroke-width="1" />
                  </pattern>
                </defs>
                <rect width="520" height="170" fill="#0D0F0E" />
                <rect width="520" height="170" fill={`url(#${gridId})`} />
                {#if sheet.previewKind === 'ortho_character'}
                  <line x1="44" y1="146" x2="476" y2="146" stroke="#98CBFF" stroke-width="1" stroke-dasharray="4 3" />
                  <line x1="48" y1="38" x2="48" y2="146" stroke="#ECB2FF" stroke-width="1.2" stroke-dasharray="3 3" />
                  <text x="16" y="96" fill="#ECB2FF" font-size="10" font-family="monospace">1,82 m</text>
                  {#each [96, 200, 304, 420] as cx, i}
                    <circle cx={cx} cy="48" r="10" fill="none" stroke={i === 3 ? '#00FFC2' : '#E5E2E1'} stroke-width="1.5" />
                    <rect x={cx - 12} y="62" width="24" height="48" rx="4" fill="none" stroke={i === 3 ? '#00FFC2' : '#E5E2E1'} stroke-width="1.5" />
                    <line x1={cx - 6} y1="110" x2={cx - 7} y2="144" stroke={i === 3 ? '#00FFC2' : '#E5E2E1'} stroke-width="1.5" />
                    <line x1={cx + 6} y1="110" x2={cx + 7} y2="144" stroke={i === 3 ? '#00FFC2' : '#E5E2E1'} stroke-width="1.5" />
                  {/each}
                {:else if sheet.previewKind === 'ortho_torii'}
                  <rect x="130" y="38" width="260" height="12" rx="2" fill="none" stroke="#00FFC2" stroke-width="1.8" />
                  <rect x="155" y="60" width="210" height="8" fill="none" stroke="#E5E2E1" stroke-width="1.4" />
                  <rect x="180" y="50" width="14" height="94" fill="none" stroke="#E5E2E1" stroke-width="1.4" />
                  <rect x="326" y="50" width="14" height="94" fill="none" stroke="#E5E2E1" stroke-width="1.4" />
                  <rect x="174" y="132" width="26" height="14" fill="none" stroke="#98CBFF" stroke-width="1.3" />
                  <rect x="320" y="132" width="26" height="14" fill="none" stroke="#98CBFF" stroke-width="1.3" />
                  <line x1="180" y1="154" x2="340" y2="154" stroke="#ECB2FF" stroke-dasharray="3 3" stroke-width="1.2" />
                  <text x="260" y="166" text-anchor="middle" fill="#A3B3AC" font-size="9" font-family="monospace">PASSAGE 2,20 m</text>
                {:else if sheet.previewKind === 'ortho_lantern'}
                  <line x1="260" y1="24" x2="260" y2="148" stroke="#98CBFF" stroke-dasharray="3 3" stroke-width="1.2" />
                  <rect x="234" y="44" width="52" height="58" rx="4" fill="none" stroke="#E5E2E1" stroke-width="1.7" />
                  <circle cx="260" cy="124" r="14" fill="none" stroke="#00FFC2" stroke-width="1.8" />
                  <circle cx="260" cy="124" r="22" fill="none" stroke="#ECB2FF" stroke-width="1.1" stroke-dasharray="3 3" />
                {:else}
                  <rect x="36" y="24" width="448" height="122" rx="4" fill="none" stroke="#98CBFF" stroke-width="1" stroke-dasharray="4 3" />
                  <line x1="170" y1="42" x2="350" y2="42" stroke="#A3B3AC" stroke-width="1.2" />
                  <text x="260" y="36" text-anchor="middle" fill="#F2F5F3" font-size="9" font-family="monospace">N 012°</text>
                  <circle cx="260" cy="88" r="10" fill="none" stroke="#ECB2FF" stroke-width="1.5" stroke-dasharray="2 2" />
                  <rect x="372" y="124" width="94" height="10" rx="5" fill="none" stroke="#00FFC2" stroke-width="1.2" />
                  <rect x="375" y="127" width="60" height="4" rx="2" fill="#00FFC2" />
                {/if}
              </svg>
            {/if}
          </div>
        </button>

        <div class="sheet-footer">
          <div class="swatch-dots" aria-label="Palette de couleurs">
            {#each (sheet.swatches || []).slice(0, 5) as hex}
              <span class="sw-dot" style="background:{hex};" title={hex}></span>
            {/each}
          </div>

          <div class="sheet-footer-actions">
            <button type="button" class="btn btn-ghost btn-sm" onclick={() => onEditDeliverable(sheet)}>
              Éditer
            </button>
            {#if sheet.status !== 'locked'}
              <button type="button" class="btn btn-pass btn-sm" onclick={() => onQuickValidateDeliverable(sheet)}>
                Valider ✓
              </button>
            {/if}
          </div>
        </div>
      </article>
    {/each}
  </div>
{:else}
  <!-- Clean Generic Step Workspace -->
  <section class="panel">
    <div class="panel-header" style="margin-bottom:14px;">
      <h3 class="panel-title">Livrables · {guide.shortLabel}</h3>
      <div style="display:flex; gap:8px; flex-wrap:wrap;">
        {#if guide.code === '3' || guide.code === '6' || guide.code === '8'}
          <button
            type="button"
            class="btn btn-sm"
            onclick={() => onOpenTechDrawer(guide.code === '3' ? 'outbox' : 'proofs')}
          >
            {guide.code === '3' ? 'Envois UEFN' : 'Contrôles qualité'} →
          </button>
        {/if}
        <input
          bind:this={importInputEl}
          type="file"
          accept="image/*,.svg,.png,.webp,.json,.md"
          aria-label="Importer un fichier dans cette étape"
          tabindex="-1"
          style="display:none;"
          onchange={handleImportSheet}
        />
        <button type="button" class="btn btn-sm" onclick={() => importInputEl?.click()}>+ Importer</button>
      </div>
    </div>

    {#if stepDeliverables.length > 0}
      <div class="grid-2">
        {#each stepDeliverables as item}
          {@const dimMeters = formatMetersCompact(item.dimensions, item.sheetCategory)}
          {@const isValid = item.status === 'locked' || item.status === 'validated'}
          <article class="generic-deliv-card">
            <button type="button" class="generic-card-trigger" onclick={() => onEditDeliverable(item)}>
              <div class="generic-card-top">
                <h4 class="generic-title">{item.title}</h4>
                <span class="badge {isValid ? 'pass' : 'warn'}">
                  {isValid ? 'Validé ✓' : 'À vérifier'}
                </span>
              </div>
              {#if dimMeters}
                <div class="mono generic-dim">{dimMeters}</div>
              {/if}
            </button>

            <div class="generic-actions">
              <button type="button" class="btn btn-ghost btn-sm" onclick={() => onEditDeliverable(item)}>
                Éditer
              </button>
              {#if item.status !== 'locked'}
                <button type="button" class="btn btn-pass btn-sm" onclick={() => onQuickValidateDeliverable(item)}>
                  Valider ✓
                </button>
              {/if}
            </div>
          </article>
        {/each}
      </div>
    {:else}
      <div class="empty-step-box">
        <p style="margin:0 0 12px; font-size:14px; color:var(--text-secondary);">
          Aucun livrable pour l'étape {guide.code}.
        </p>
        <div style="display:flex; gap:8px; justify-content:center; flex-wrap:wrap;">
          <button type="button" class="btn btn-sm" onclick={() => importInputEl?.click()}>+ Importer</button>
          <button type="button" class="btn btn-primary btn-sm" onclick={() => onOpenTechDrawer('overview')}>
            Ouvrir Système →
          </button>
        </div>
      </div>
    {/if}
  </section>
{/if}

<style>
  .stepper-bar {
    background: var(--bg-surface, #151716);
    border: 1px solid var(--border-subtle, #262A28);
    border-radius: var(--radius-md);
    padding: 8px 12px;
    margin-bottom: 14px;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    flex-wrap: wrap;
  }
  .stepper-group {
    display: flex;
    align-items: center;
    gap: 4px;
    flex-wrap: wrap;
  }
  .step-pill {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 5px 10px;
    border-radius: 9999px;
    border: 1px solid var(--border-subtle, #262A28);
    background: var(--bg-elevated, #1E2120);
    color: var(--text-secondary);
    font-family: var(--font-sans);
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    white-space: nowrap;
    transition: border-color 0.14s ease, background 0.14s ease, color 0.14s ease;
  }
  .step-pill:hover {
    border-color: var(--accent);
    color: var(--text-primary);
  }
  .step-pill.done {
    background: var(--status-pass-bg);
    color: var(--status-pass);
    border-color: rgba(0, 255, 194, 0.24);
  }
  .step-pill.selected {
    background: var(--accent);
    color: var(--accent-ink);
    border-color: var(--accent);
    font-weight: 700;
    padding: 5px 13px;
  }
  .step-ok {
    font-weight: 700;
  }
  .stepper-sep {
    color: var(--border-strong, #3A4641);
    font-weight: 700;
    padding: 0 2px;
  }

  .goal-bar {
    background: var(--bg-surface, #151716);
    border: 1px solid var(--border-subtle, #262A28);
    border-left: 3px solid var(--accent);
    border-radius: var(--radius-md);
    padding: 12px 18px;
    margin-bottom: 16px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    flex-wrap: wrap;
  }
  .goal-text {
    display: flex;
    align-items: baseline;
    gap: 12px;
    flex-wrap: wrap;
    min-width: 0;
  }
  .goal-title {
    margin: 0;
    font-family: var(--font-sans);
    font-size: 15px;
    font-weight: 700;
    color: var(--text-primary);
    white-space: nowrap;
  }
  .goal-desc {
    margin: 0;
    font-family: var(--font-sans);
    font-size: 14px;
    color: var(--text-secondary);
  }

  .gate-confirm-panel {
    margin-bottom: 16px;
    border-color: var(--accent);
  }

  .sheets-toolbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    margin-bottom: 14px;
    flex-wrap: wrap;
  }
  .filter-pills {
    display: flex;
    gap: 6px;
    flex-wrap: wrap;
  }
  .f-pill {
    padding: 6px 13px;
    border-radius: 9999px;
    border: 1px solid var(--border-subtle, #262A28);
    background: var(--bg-surface, #151716);
    color: var(--text-secondary);
    font-family: var(--font-sans);
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.14s ease;
  }
  .f-pill:hover {
    border-color: var(--accent);
    color: var(--text-primary);
  }
  .f-pill.active {
    background: var(--accent);
    color: var(--accent-ink);
    border-color: var(--accent);
    font-weight: 700;
  }
  .toolbar-right {
    display: flex;
    align-items: center;
    gap: 8px;
  }

  .sheets-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 14px;
  }
  .sheet-card {
    background: var(--bg-surface, #151716);
    border: 1px solid var(--border-subtle, #262A28);
    border-radius: var(--radius-md);
    padding: 14px;
    display: flex;
    flex-direction: column;
    gap: 10px;
    transition: border-color 0.14s ease;
  }
  .sheet-card:hover {
    border-color: var(--border-strong, #3A4641);
  }
  .sheet-card-trigger {
    border: none;
    background: transparent;
    padding: 0;
    text-align: left;
    cursor: pointer;
    display: flex;
    flex-direction: column;
    gap: 10px;
    width: 100%;
  }
  .sheet-card-head {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 10px;
  }
  .sheet-title-wrap {
    display: flex;
    flex-direction: column;
    gap: 3px;
    min-width: 0;
  }
  .sheet-title-wrap h3 {
    margin: 0;
    font-family: var(--font-sans);
    font-size: 15px;
    font-weight: 700;
    color: var(--text-primary);
  }
  .sheet-dim {
    font-size: 12px;
    color: var(--tertiary, #98CBFF);
  }
  .sheet-visual {
    border-radius: var(--radius-sm);
    overflow: hidden;
    border: 1px solid var(--border-subtle, #262A28);
    background: #0D0F0E;
    width: 100%;
  }
  .sheet-svg {
    display: block;
    width: 100%;
    height: auto;
  }
  .sheet-custom-img {
    display: block;
    width: 100%;
    max-height: 190px;
    object-fit: contain;
    background: #0D0F0E;
  }
  .sheet-footer {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    padding-top: 8px;
    border-top: 1px solid var(--border-subtle, #262A28);
  }
  .swatch-dots {
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .sw-dot {
    width: 12px;
    height: 12px;
    border-radius: 50%;
    border: 1px solid rgba(255, 255, 255, 0.22);
    display: inline-block;
  }
  .sheet-footer-actions {
    display: flex;
    align-items: center;
    gap: 6px;
  }

  .generic-deliv-card {
    background: var(--bg-elevated, #1E2120);
    border: 1px solid var(--border-subtle, #262A28);
    border-radius: var(--radius-md);
    padding: 14px;
    display: flex;
    flex-direction: column;
    gap: 10px;
    transition: border-color 0.14s ease;
  }
  .generic-deliv-card:hover {
    border-color: var(--border-strong, #3A4641);
  }
  .generic-card-trigger {
    border: none;
    background: transparent;
    padding: 0;
    text-align: left;
    cursor: pointer;
    display: flex;
    flex-direction: column;
    gap: 6px;
    width: 100%;
  }
  .generic-card-top {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 10px;
  }
  .generic-title {
    margin: 0;
    font-family: var(--font-sans);
    font-size: 14px;
    font-weight: 700;
    color: var(--text-primary);
  }
  .generic-dim {
    font-size: 12px;
    color: var(--tertiary, #98CBFF);
  }
  .generic-actions {
    display: flex;
    align-items: center;
    justify-content: flex-end;
    gap: 6px;
    padding-top: 8px;
    border-top: 1px solid var(--border-subtle, #262A28);
  }
  .empty-step-box {
    text-align: center;
    padding: 28px 20px;
    background: var(--bg-elevated, #1E2120);
    border: 1px dashed var(--border-strong, #3A4641);
    border-radius: var(--radius-md);
  }

  @media (max-width: 920px) {
    .sheets-grid {
      grid-template-columns: 1fr;
    }
  }
</style>
