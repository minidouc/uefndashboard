<script>
  import { rpc } from '../lib/rpc.js';
  import { STUDIO_STAGES, FALLBACK_PHASES, getPhaseGuide } from '../lib/studioData.js';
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
  let viewMode = $state('grid');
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

  let validatedCount = $derived(
    stepDeliverables.filter((d) => d.status === 'locked' || d.status === 'validated').length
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
        critiqueNote: 'Fichier fourni directement par l\'auteur.',
        dimensions: { l: 512, p: 512, h: 384 },
        swatches: ['#C84B28', '#17191C', '#F5F3EE'],
        notes: 'Importé manuellement depuis le poste local.',
        prompt: 'Création manuelle (hors générateur IA).',
        previewKind: 'ortho_torii',
        customImageUrl: String(reader.result)
      });
      notify(`Feuille « ${cleanName} » importée dans l'étape ${guide.code}.`);
    };
    reader.readAsDataURL(file);
    e.target.value = '';
  }
</script>

<!-- 1. Horizontal Guided Phase Stepper (0 -> 9 grouped in 3 stages) -->
<nav class="stepper-bar" aria-label="Phases du projet UEFN">
  {#each STUDIO_STAGES as stage, sIdx}
    {@const stagePhases = phases.filter((p) => p.stage === stage.id)}
    <div class="stepper-group">
      <span class="stepper-group-label">{stage.title}</span>
      <div class="stepper-pills">
        {#each stagePhases as ph}
          {@const idx = phases.findIndex((x) => x.id === ph.id)}
          {@const isSelected = ph.id === activePhase?.id}
          {@const isDone = idx < currentProjectPhaseIdx}
          {@const g = getPhaseGuide(ph)}
          <button
            id="step-pill-{ph.id}"
            class="step-pill"
            class:selected={isSelected}
            class:done={isDone && !isSelected}
            onclick={() => onSelectPhase(ph.id)}
          >
            <span class="mono">{ph.code}</span>
            <span class="step-pill-name">{g.shortLabel}</span>
            {#if isDone && !isSelected}
              <span class="step-ok">✓</span>
            {/if}
          </button>
        {/each}
      </div>
    </div>
    {#if sIdx < STUDIO_STAGES.length - 1}
      <span class="stepper-arrow" aria-hidden="true">→</span>
    {/if}
  {/each}
</nav>

<!-- 2. Guided Tutorial Banner (Golden Rule: AI prepared / Expected from you / Validate & Continue) -->
<section class="tuto-banner">
  <div class="tuto-columns">
    <div class="tuto-col">
      <div class="tuto-label accent">CE QUE L'IA A PRÉPARÉ · PHASE {guide.code}</div>
      <p>{guide.aiPrepared}</p>
    </div>
    <div class="tuto-col">
      <div class="tuto-label">CE QU'ON ATTEND DE TOI</div>
      <p>{guide.expectedFromYou}</p>
    </div>
  </div>
  <div class="tuto-cta">
    <button id="btn-validate-step" class="btn btn-primary" onclick={openValidateStep} disabled={busy}>
      Valider cette étape &amp; Continuer →
    </button>
    {#if stepDeliverables.length > 0}
      <div class="tuto-progress mono">
        <div class="mini-track">
          <div
            class="mini-fill"
            style="width:{Math.round((validatedCount / stepDeliverables.length) * 100)}%;"
          ></div>
        </div>
        <span>{validatedCount}/{stepDeliverables.length} livrables validés</span>
      </div>
    {:else}
      <span class="mono" style="font-size:11px; color:var(--text-secondary);">
        Étape {activePhaseIdx + 1}/{phases.length}
      </span>
    {/if}
  </div>
</section>

<!-- Inline Human Validation Confirmation -->
{#if showGateDialog}
  <form class="panel gate-confirm-panel" onsubmit={confirmStepAndContinue}>
    <div class="panel-header" style="margin-bottom:10px;">
      <div>
        <h3 class="panel-title">Validation humaine — Phase {guide.code} ({guide.shortLabel})</h3>
        <p class="panel-subtitle">
          Votre décision est signée et journalisée en provenance <code class="mono">human</code> avant de passer à la suite.
        </p>
      </div>
      <button type="button" class="btn btn-ghost btn-sm" onclick={() => (showGateDialog = false)}>Annuler</button>
    </div>
    <div class="grid-2">
      <div class="field">
        <label for="step-gate-citation">Citation exacte de validation humaine</label>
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

<!-- 3. Step-Specific Workspace (ONLY what belongs to this step) -->
{#if isPhase2A}
  <PlanInspector {activeProject} {notify} />
{:else if isPhase2BPlus}
  <!-- Phase 2B+ Design Sheets Toolbar -->
  <div class="sheets-toolbar">
    <div class="filter-pills">
      <button class="f-pill" class:active={sheetFilter === 'all'} onclick={() => (sheetFilter = 'all')}>
        Tout ({stepDeliverables.length})
      </button>
      <button class="f-pill" class:active={sheetFilter === 'personnages'} onclick={() => (sheetFilter = 'personnages')}>
        Personnages ({stepDeliverables.filter((d) => d.sheetCategory === 'personnages').length})
      </button>
      <button class="f-pill" class:active={sheetFilter === 'objets_heros'} onclick={() => (sheetFilter = 'objets_heros')}>
        Objets héros 3D ({stepDeliverables.filter((d) => d.sheetCategory === 'objets_heros').length})
      </button>
      <button class="f-pill" class:active={sheetFilter === 'interface_hud'} onclick={() => (sheetFilter = 'interface_hud')}>
        Interface HUD ({stepDeliverables.filter((d) => d.sheetCategory === 'interface_hud').length})
      </button>
    </div>

    <div class="toolbar-right">
      <div class="view-switch">
        <button class="v-btn" class:active={viewMode === 'grid'} onclick={() => (viewMode = 'grid')}>Grille</button>
        <button class="v-btn" class:active={viewMode === 'list'} onclick={() => (viewMode = 'list')}>Liste</button>
      </div>
      <input
        bind:this={importInputEl}
        type="file"
        accept="image/*,.svg,.png,.webp"
        style="display:none;"
        onchange={handleImportSheet}
      />
      <button class="btn btn-sm" onclick={() => importInputEl?.click()}>+ Importer une feuille</button>
    </div>
  </div>

  <!-- Design Sheet Cards -->
  <div class={viewMode === 'grid' ? 'sheets-grid' : 'sheets-list'}>
    {#each filteredSheets as sheet}
      <article class="sheet-card">
        <div class="sheet-card-head">
          <div>
            <div class="sheet-meta-row">
              <span class="badge">{sheet.sheetCategory === 'personnages' ? 'Personnages' : sheet.sheetCategory === 'interface_hud' ? 'Interface HUD' : 'Objets héros 3D'}</span>
              <span class="mono" style="font-size:11px; color:var(--text-secondary);">
                {sheet.version} · {sheet.dimensions?.h ? `${sheet.dimensions.h} × ${sheet.dimensions.l} cm` : sheet.subtitle}
              </span>
            </div>
            <h3>{sheet.title}</h3>
          </div>
          <span class="badge {sheet.status === 'locked' || sheet.status === 'validated' ? 'pass' : 'warn'}">
            {sheet.status === 'locked' ? 'Verrouillé' : sheet.status === 'validated' ? 'Validé' : 'À revoir'}
          </span>
        </div>

        <!-- Orthographic Preview -->
        <div class="sheet-visual">
          {#if sheet.customImageUrl}
            <img src={sheet.customImageUrl} alt={sheet.title} class="sheet-custom-img" />
          {:else}
            <svg viewBox="0 0 520 180" class="sheet-svg" aria-label={sheet.title}>
              <rect width="520" height="180" fill="#17191C" />
              {#if sheet.previewKind === 'ortho_character'}
                <text x="14" y="20" fill="#C84B28" font-size="9" font-family="monospace">ORTHO-4V // REF: KT-09</text>
                <text x="345" y="20" fill="#9BA1A8" font-size="9" font-family="monospace">[A] FACE [B] PROFIL [C] DOS [D] 3/4</text>
                {#each [80, 190, 300, 420] as cx, i}
                  <circle cx={cx} cy="56" r="10" fill="none" stroke={i === 3 ? '#C84B28' : '#EDF2F4'} stroke-width="1.4" />
                  <rect x={cx - 12} y="70" width="24" height="48" rx="4" fill="none" stroke={i === 3 ? '#C84B28' : '#EDF2F4'} stroke-width="1.4" />
                  <line x1={cx - 6} y1="118" x2={cx - 7} y2="152" stroke={i === 3 ? '#C84B28' : '#EDF2F4'} stroke-width="1.4" />
                  <line x1={cx + 6} y1="118" x2={cx + 7} y2="152" stroke={i === 3 ? '#C84B28' : '#EDF2F4'} stroke-width="1.4" />
                {/each}
              {:else if sheet.previewKind === 'ortho_torii'}
                <text x="14" y="20" fill="#C84B28" font-size="9" font-family="monospace">PROP-HERO // COTES : H:{sheet.dimensions.h} L:{sheet.dimensions.l}</text>
                <rect x="130" y="48" width="260" height="12" fill="none" stroke="#C84B28" stroke-width="1.8" />
                <rect x="155" y="70" width="210" height="8" fill="none" stroke="#EDF2F4" stroke-width="1.3" />
                <rect x="180" y="60" width="14" height="94" fill="none" stroke="#EDF2F4" stroke-width="1.4" />
                <rect x="326" y="60" width="14" height="94" fill="none" stroke="#EDF2F4" stroke-width="1.4" />
                <line x1="180" y1="164" x2="340" y2="164" stroke="#9BA1A8" stroke-dasharray="3 3" />
              {:else if sheet.previewKind === 'ortho_lantern'}
                <text x="14" y="20" fill="#1D7F54" font-size="9" font-family="monospace">HOOK-SOCKET // VOL-COL: R=45cm</text>
                <line x1="260" y1="32" x2="260" y2="156" stroke="#9BA1A8" stroke-dasharray="3 3" />
                <rect x="234" y="56" width="52" height="58" rx="4" fill="none" stroke="#F4A261" stroke-width="1.8" />
                <circle cx="260" cy="134" r="14" fill="none" stroke="#C84B28" stroke-width="1.8" />
              {:else}
                <text x="14" y="20" fill="#C84B28" font-size="9" font-family="monospace">CANVAS HUD 16:9 // SCALE 1.0</text>
                <line x1="170" y1="46" x2="350" y2="46" stroke="#9BA1A8" stroke-width="1.2" />
                <text x="260" y="40" text-anchor="middle" fill="#C84B28" font-size="9" font-family="monospace">N 012°</text>
                <circle cx="260" cy="96" r="10" fill="none" stroke="#C84B28" stroke-dasharray="2 2" />
                <rect x="380" y="138" width="90" height="8" rx="3" fill="none" stroke="#1D7F54" />
                <rect x="382" y="140" width="58" height="4" rx="2" fill="#1D7F54" />
              {/if}
            </svg>
          {/if}
          <div class="sheet-swatches mono">
            <span>NUANCIER</span>
            <div class="swatch-inline">
              {#each sheet.swatches || [] as hex}
                <span class="sw-item"><span class="sw-box" style="background:{hex};"></span>{hex}</span>
              {/each}
            </div>
          </div>
        </div>

        <!-- Critique Row -->
        <div class="sheet-critique-row">
          <span class="badge {sheet.critiqueStatus === 'PASS' ? 'pass' : 'warn'}">
            CRITIQUE : {sheet.critiqueStatus === 'PASS' ? `PASS ${sheet.critiqueScore}` : sheet.critiqueScore}
          </span>
          <span class="critique-note-text">{sheet.critiqueNote}</span>
        </div>

        <!-- Actions -->
        <div class="sheet-actions">
          <button class="btn btn-ghost btn-sm" onclick={() => onEditDeliverable(sheet)}>
            Modifier / Remplacer
          </button>
          {#if sheet.status === 'locked'}
            <button class="btn btn-sm" style="color:var(--status-pass); border-color:var(--status-pass);" onclick={() => onEditDeliverable(sheet)}>
              Verrouillé ✓
            </button>
          {:else}
            <button class="btn btn-primary btn-sm" onclick={() => onQuickValidateDeliverable(sheet)}>
              Valider ✓
            </button>
          {/if}
        </div>
      </article>
    {/each}
  </div>
{:else}
  <!-- Generic Guided Step Workspace for Phases 0, 1, 2B, 3, 4, 5, 6, 7, 8, 9 -->
  <section class="panel">
    <div class="panel-header">
      <div>
        <h2 class="panel-title">Livrables produits à l'étape {guide.code} — {guide.shortLabel}</h2>
        <p class="panel-subtitle">Seuls les livrables de cette étape sont affichés ici. Vous pouvez les modifier, remplacer ou verrouiller.</p>
      </div>
      <div style="display:flex; gap:8px; flex-wrap:wrap;">
        {#if guide.code === '3' || guide.code === '6' || guide.code === '8'}
          <button class="btn btn-sm" onclick={() => onOpenTechDrawer(guide.code === '3' ? 'outbox' : 'proofs')}>
            Ouvrir {guide.code === '3' ? 'Outbox' : 'Validateurs'} dans Capot technique
          </button>
        {/if}
        <input
          bind:this={importInputEl}
          type="file"
          accept="image/*,.svg,.png,.webp,.json,.md"
          style="display:none;"
          onchange={handleImportSheet}
        />
        <button class="btn btn-sm" onclick={() => importInputEl?.click()}>+ Importer un livrable</button>
      </div>
    </div>

    {#if stepDeliverables.length > 0}
      <div class="grid-2">
        {#each stepDeliverables as item}
          <article class="generic-deliv-card">
            <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:8px;">
              <div>
                <span class="mono" style="font-size:11px; color:var(--text-secondary);">{item.path}</span>
                <h3 style="margin:3px 0 4px; font-size:15px;">{item.title}</h3>
                <p style="margin:0; font-size:12px; color:var(--text-secondary);">{item.subtitle}</p>
              </div>
              <span class="badge {item.status === 'locked' || item.status === 'validated' ? 'pass' : 'warn'}">
                {item.status === 'locked' ? 'Verrouillé ✓' : item.status === 'validated' ? 'Validé ✓' : 'À valider'}
              </span>
            </div>
            <p class="generic-notes">{item.notes}</p>
            <div class="sheet-actions" style="margin-top:10px; padding-top:10px; border-top:1px solid var(--border-subtle);">
              <button class="btn btn-ghost btn-sm" onclick={() => onEditDeliverable(item)}>
                Modifier / Remplacer
              </button>
              {#if item.status !== 'locked'}
                <button class="btn btn-pass btn-sm" onclick={() => onQuickValidateDeliverable(item)}>
                  Valider &amp; Verrouiller ✓
                </button>
              {/if}
            </div>
          </article>
        {/each}
      </div>
    {:else}
      <div class="empty-step-box">
        <p style="margin:0 0 8px;">Aucun livrable encore enregistré pour l'étape <strong>{guide.code} ({guide.shortLabel})</strong>.</p>
        <p class="panel-subtitle" style="margin:0 0 12px;">
          Vous pouvez importer un fichier directement ou lancer un agent spécialisé depuis le Capot technique.
        </p>
        <div style="display:flex; gap:8px; justify-content:center; flex-wrap:wrap;">
          <button class="btn btn-sm" onclick={() => importInputEl?.click()}>+ Importer un livrable</button>
          <button class="btn btn-primary btn-sm" onclick={() => onOpenTechDrawer('agent')}>
            Lancer un agent IA →
          </button>
        </div>
      </div>
    {/if}
  </section>
{/if}

<style>
  .stepper-bar {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 10px 14px;
    margin-bottom: 16px;
    display: flex;
    align-items: center;
    gap: 10px;
    overflow-x: auto;
  }
  .stepper-group {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-shrink: 0;
  }
  .stepper-group-label {
    font-family: var(--font-mono);
    font-size: 10px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--text-secondary);
    white-space: nowrap;
  }
  .stepper-pills {
    display: flex;
    gap: 5px;
  }
  .step-pill {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 5px 9px;
    border-radius: var(--radius-sm);
    border: 1px solid var(--border-subtle);
    background: var(--bg-canvas);
    color: var(--text-secondary);
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    white-space: nowrap;
    transition: all 0.14s ease;
  }
  .step-pill:hover {
    border-color: var(--border-strong);
    color: var(--text-primary);
  }
  .step-pill.done {
    background: var(--status-pass-bg);
    color: var(--status-pass);
    border-color: transparent;
  }
  .step-pill.selected {
    background: var(--accent);
    color: #FFFFFF;
    border-color: var(--accent);
  }
  .step-ok {
    font-weight: 700;
  }
  .stepper-arrow {
    color: var(--border-strong);
    font-weight: 700;
    flex-shrink: 0;
  }

  .tuto-banner {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-left: 3px solid var(--accent);
    border-radius: var(--radius-md);
    padding: 16px 20px;
    margin-bottom: 16px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 20px;
    flex-wrap: wrap;
  }
  .tuto-columns {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 20px;
    flex: 1;
    min-width: 280px;
  }
  .tuto-label {
    font-family: var(--font-mono);
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.06em;
    color: var(--text-secondary);
    margin-bottom: 4px;
  }
  .tuto-label.accent {
    color: var(--accent);
  }
  .tuto-col p {
    margin: 0;
    font-size: 13px;
    color: var(--text-primary);
    line-height: 1.45;
  }
  .tuto-cta {
    display: flex;
    flex-direction: column;
    align-items: flex-end;
    gap: 7px;
  }
  .tuto-progress {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 11px;
    color: var(--text-secondary);
  }
  .mini-track {
    width: 70px;
    height: 5px;
    border-radius: 99px;
    background: var(--border-subtle);
    overflow: hidden;
  }
  .mini-fill {
    height: 100%;
    background: var(--status-pass);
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
    margin-bottom: 16px;
    flex-wrap: wrap;
  }
  .filter-pills {
    display: flex;
    gap: 6px;
    flex-wrap: wrap;
  }
  .f-pill {
    padding: 6px 12px;
    border-radius: 99px;
    border: 1px solid var(--border-subtle);
    background: var(--bg-surface);
    color: var(--text-secondary);
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
  }
  .f-pill.active {
    background: var(--text-primary);
    color: var(--bg-surface);
    border-color: var(--text-primary);
  }
  .toolbar-right {
    display: flex;
    align-items: center;
    gap: 8px;
  }
  .view-switch {
    display: inline-flex;
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    padding: 2px;
  }
  .v-btn {
    border: none;
    background: transparent;
    color: var(--text-secondary);
    font-size: 12px;
    font-weight: 600;
    padding: 4px 10px;
    border-radius: 4px;
    cursor: pointer;
  }
  .v-btn.active {
    background: var(--bg-elevated);
    color: var(--text-primary);
  }

  .sheets-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 16px;
  }
  .sheets-list {
    display: flex;
    flex-direction: column;
    gap: 14px;
  }
  .sheet-card {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 16px;
    display: flex;
    flex-direction: column;
    gap: 12px;
  }
  .sheet-card-head {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 10px;
  }
  .sheet-meta-row {
    display: flex;
    align-items: center;
    gap: 8px;
    margin-bottom: 4px;
    flex-wrap: wrap;
  }
  .sheet-card-head h3 {
    margin: 0;
    font-size: 16px;
    font-weight: 700;
  }
  .sheet-visual {
    border-radius: var(--radius-sm);
    overflow: hidden;
    border: 1px solid var(--border-subtle);
    background: #17191C;
  }
  .sheet-svg {
    display: block;
    width: 100%;
    height: auto;
  }
  .sheet-custom-img {
    display: block;
    width: 100%;
    max-height: 210px;
    object-fit: contain;
    background: #141517;
  }
  .sheet-swatches {
    padding: 7px 12px;
    border-top: 1px solid rgba(255, 255, 255, 0.08);
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    font-size: 10px;
    color: #9BA1A8;
    flex-wrap: wrap;
  }
  .swatch-inline {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
  }
  .sw-item {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    color: #ECEAE4;
  }
  .sw-box {
    width: 9px;
    height: 9px;
    border-radius: 2px;
  }
  .sheet-critique-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    flex-wrap: wrap;
    font-size: 12px;
  }
  .critique-note-text {
    color: var(--text-secondary);
    flex: 1;
    text-align: right;
  }
  .sheet-actions {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    padding-top: 8px;
    border-top: 1px solid var(--border-subtle);
  }
  .generic-deliv-card {
    background: var(--bg-canvas);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    padding: 14px;
    display: flex;
    flex-direction: column;
  }
  .generic-notes {
    margin: 10px 0 0;
    font-size: 13px;
    color: var(--text-primary);
    flex: 1;
  }
  .empty-step-box {
    text-align: center;
    padding: 36px 20px;
    background: var(--bg-canvas);
    border: 1px dashed var(--border-strong);
    border-radius: var(--radius-sm);
  }

  @media (max-width: 920px) {
    .tuto-columns, .sheets-grid {
      grid-template-columns: 1fr;
    }
    .tuto-cta {
      align-items: flex-start;
    }
    .critique-note-text {
      text-align: left;
    }
  }
</style>
