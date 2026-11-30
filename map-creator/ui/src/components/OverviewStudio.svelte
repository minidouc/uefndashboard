<script>
  import { onMount } from 'svelte';
  import { rpc } from '../lib/rpc.js';
  import {
    STUDIO_STAGES,
    FALLBACK_PHASES,
    getPhaseGuide,
    formatMetersCompact
  } from '../lib/studioData.js';

  let {
    pipelineData,
    health,
    deliverables,
    activeProject,
    onJumpToStep,
    onEditDeliverable,
    onRefresh,
    notify
  } = $props();

  let galleryFilter = $state('all');
  let districts = $state([]);
  let busy = $state(false);

  let state = $derived(pipelineData?.state);
  let phases = $derived(pipelineData?.phases?.length ? pipelineData.phases : FALLBACK_PHASES);
  let currentPhaseIdx = $derived(
    Math.max(0, phases.findIndex((p) => p.id === state?.phase))
  );
  let currentPhaseObj = $derived(phases[currentPhaseIdx] || phases[0]);
  let currentGuide = $derived(getPhaseGuide(currentPhaseObj));

  let filteredDeliverables = $derived(
    galleryFilter === 'all'
      ? deliverables
      : deliverables.filter((d) => d.galleryType === galleryFilter)
  );

  let totalMemoryKb = $derived(
    districts.reduce((acc, d) => acc + (d.estimated_memory_kb || 0), 0)
  );
  let totalBudgetKb = $derived(
    districts.reduce((acc, d) => acc + (d.memory_budget_kb || 35000), 0) || 100000
  );
  let memPct = $derived(
    totalBudgetKb > 0 ? Math.min(100, Math.round((totalMemoryKb / totalBudgetKb) * 100)) : 0
  );

  async function loadDistricts() {
    try {
      const listRes = await rpc('plan.list');
      const ids = listRes.plans || [];
      const loaded = await Promise.all(
        ids.map(async (did) => {
          try {
            const detail = await rpc('plan.get', { district_id: did });
            return {
              id: did,
              label: detail.plan?.name || did,
              estimated_memory_kb: detail.check?.estimated_memory_kb ?? 0,
              memory_budget_kb: detail.plan?.memory_budget_kb ?? 35000,
              verdict: detail.check?.verdict || 'PASS'
            };
          } catch {
            return {
              id: did,
              label: did,
              estimated_memory_kb: 0,
              memory_budget_kb: 35000,
              verdict: 'PASS'
            };
          }
        })
      );
      districts = loaded;
    } catch {
      districts = [];
    }
  }

  async function toggleMode(mode) {
    if (state?.mode === mode || busy) return;
    busy = true;
    try {
      await rpc('pipeline.set_mode', { mode });
      notify(`Mode basculé sur ${mode === 'prototype' ? 'Prototype' : 'Production'}.`);
      await onRefresh();
    } catch (e) {
      notify(e.message, true);
    } finally {
      busy = false;
    }
  }

  onMount(loadDistricts);

  $effect(() => {
    if (activeProject) loadDistricts();
  });
</script>

<!-- 1. Compact Summary Card -->
<section class="panel summary-card">
  <div class="summary-top">
    <p class="summary-pitch">
      Un quartier esplanade où le joueur enchaîne escalade, grappin et activation de balises.
    </p>

    <div class="summary-actions">
      <div class="mode-toggle" role="group" aria-label="Mode du projet">
        <button
          type="button"
          class="mode-btn"
          class:active={state?.mode !== 'prototype'}
          onclick={() => toggleMode('production')}
          disabled={busy}
        >
          Production
        </button>
        <button
          type="button"
          class="mode-btn"
          class:active={state?.mode === 'prototype'}
          onclick={() => toggleMode('prototype')}
          disabled={busy}
        >
          Prototype
        </button>
      </div>

      <button
        type="button"
        id="btn-resume-step"
        class="btn btn-primary"
        onclick={() => onJumpToStep(currentPhaseObj?.id)}
      >
        Reprendre →
      </button>
    </div>
  </div>

  <div class="summary-metrics">
    <div class="metric-cell">
      <span class="section-label">Action</span>
      <strong>Grappiner &amp; Glisser</strong>
    </div>
    <div class="metric-cell">
      <span class="section-label">Étape actuelle</span>
      <strong>{currentGuide.code} · {currentGuide.shortLabel}</strong>
    </div>
    <div class="metric-cell">
      <span class="section-label">Mémoire</span>
      <strong class="mono">
        {totalMemoryKb.toLocaleString('fr-FR')} / {totalBudgetKb.toLocaleString('fr-FR')} Ko
        <span class="badge pass" style="margin-left:6px;">{memPct}%</span>
      </strong>
    </div>
  </div>
</section>

<!-- 2. Global Pipeline Strip (3 Stages) -->
<section class="panel" style="margin-top:16px;">
  <div class="stages-strip">
    {#each STUDIO_STAGES as stage}
      {@const stagePhases = phases.filter((p) => p.stage === stage.id)}
      <div class="stage-box">
        <div class="stage-box-head">
          <span class="section-label">{stage.number} · {stage.title}</span>
        </div>
        <div class="stage-chips">
          {#each stagePhases as ph}
            {@const idx = phases.findIndex((x) => x.id === ph.id)}
            {@const isCurrent = ph.id === state?.phase}
            {@const isDone = idx < currentPhaseIdx}
            {@const guide = getPhaseGuide(ph)}
            <button
              type="button"
              class="phase-pill"
              class:current={isCurrent}
              class:done={isDone && !isCurrent}
              aria-current={isCurrent ? 'step' : undefined}
              onclick={() => onJumpToStep(ph.id)}
            >
              <span class="mono phase-pill-code">{ph.code}</span>
              <span class="phase-pill-label">{guide.shortLabel}</span>
              {#if isDone && !isCurrent}
                <span class="phase-check">✓</span>
              {/if}
            </button>
          {/each}
        </div>
      </div>
    {/each}
  </div>
</section>

<!-- 3. Lower Two-Column Section: Compact District Memory & Clean Deliverables Grid -->
<div class="overview-lower">
  <!-- Left: Compact District Memory -->
  <section class="panel">
    <div class="panel-header" style="margin-bottom:12px;">
      <h2 class="panel-title">Mémoire quartiers</h2>
      <span class="badge pass">{memPct}%</span>
    </div>

    <div class="district-list">
      {#each districts as dist}
        {@const pct = dist.memory_budget_kb > 0 ? Math.min(100, Math.round((dist.estimated_memory_kb / dist.memory_budget_kb) * 100)) : 0}
        <div class="district-card">
          <div class="district-top">
            <strong>{dist.label}</strong>
            <span class="badge {dist.verdict === 'PASS' ? 'pass' : 'fail'}">{dist.verdict}</span>
          </div>
          <div class="mem-track">
            <div class="mem-fill" class:warn={pct > 80} style="width:{pct}%;"></div>
          </div>
          <div class="district-meta mono">
            <span>{dist.estimated_memory_kb.toLocaleString('fr-FR')} Ko</span>
            <span>{pct}%</span>
          </div>
        </div>
      {:else}
        <div class="district-card">
          <span class="panel-subtitle" style="margin:0;">Aucun plan enregistré en étape 2A.</span>
        </div>
      {/each}
    </div>
  </section>

  <!-- Right: Clean Deliverables Grid -->
  <section class="panel">
    <div class="panel-header" style="margin-bottom:14px;">
      <h2 class="panel-title">Livrables</h2>
      <div class="gallery-tabs" role="tablist" aria-label="Filtrer les livrables">
        <button
          type="button"
          role="tab"
          aria-selected={galleryFilter === 'all'}
          class="tab-pill"
          class:active={galleryFilter === 'all'}
          onclick={() => (galleryFilter = 'all')}
        >
          Tout ({deliverables.length})
        </button>
        <button
          type="button"
          role="tab"
          aria-selected={galleryFilter === 'textes'}
          class="tab-pill"
          class:active={galleryFilter === 'textes'}
          onclick={() => (galleryFilter = 'textes')}
        >
          Textes ({deliverables.filter((d) => d.galleryType === 'textes').length})
        </button>
        <button
          type="button"
          role="tab"
          aria-selected={galleryFilter === 'plans'}
          class="tab-pill"
          class:active={galleryFilter === 'plans'}
          onclick={() => (galleryFilter = 'plans')}
        >
          Plans 2D ({deliverables.filter((d) => d.galleryType === 'plans').length})
        </button>
        <button
          type="button"
          role="tab"
          aria-selected={galleryFilter === 'feuilles'}
          class="tab-pill"
          class:active={galleryFilter === 'feuilles'}
          onclick={() => (galleryFilter = 'feuilles')}
        >
          Planches ({deliverables.filter((d) => d.galleryType === 'feuilles').length})
        </button>
      </div>
    </div>

    <div class="gallery-grid">
      {#each filteredDeliverables as item}
        {@const dimLabel = formatMetersCompact(item.dimensions, item.sheetCategory)}
        {@const isValid = item.status === 'locked' || item.status === 'validated'}
        <button type="button" class="deliverable-card" onclick={() => onEditDeliverable(item)}>
          <div class="deliv-thumb">
            {#if item.customImageUrl}
              <img src={item.customImageUrl} alt={item.title} class="thumb-img" />
            {:else if item.previewKind === 'palette'}
              <div class="thumb-palette">
                {#each item.swatches || [] as hex}
                  <div style="background:{hex}; flex:1;"></div>
                {/each}
              </div>
            {:else if item.previewKind === 'code'}
              <pre class="thumb-code mono">using &#123; /Fortnite.com/Devices &#125;
OnPlayerGrapple(Agent):void=
  ApplyImpulse(Vector3&#123;Z:=450&#125;)</pre>
            {:else if item.previewKind === 'plan'}
              <div class="thumb-blueprint">
                <div class="bp-box a"></div>
                <div class="bp-box c"></div>
                <span class="mono bp-label">5,12 m</span>
              </div>
            {:else}
              <div class="thumb-ortho mono">
                <span class="thumb-ver">{item.phaseCode}</span>
                {#if dimLabel}
                  <span class="thumb-dims">{dimLabel}</span>
                {/if}
              </div>
            {/if}
          </div>

          <div class="deliv-footer">
            <h3 class="deliv-title">{item.title}</h3>
            <span class="badge {isValid ? 'pass' : 'warn'}">
              {isValid ? 'Validé ✓' : 'À vérifier'}
            </span>
          </div>
        </button>
      {/each}
    </div>
  </section>
</div>

<style>
  .summary-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 16px;
    flex-wrap: wrap;
  }
  .summary-pitch {
    margin: 0;
    color: var(--text-primary);
    max-width: 640px;
    font-family: var(--font-sans);
    font-size: 15px;
    line-height: 1.5;
  }
  .summary-actions {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
  }
  .mode-toggle {
    display: inline-flex;
    padding: 3px;
    border-radius: 9999px;
    background: var(--bg-elevated, #1E2120);
    border: 1px solid var(--border-subtle, #262A28);
    gap: 2px;
  }
  .mode-btn {
    border: none;
    background: transparent;
    color: var(--text-secondary);
    font-family: var(--font-sans);
    font-size: 12px;
    font-weight: 600;
    padding: 5px 12px;
    border-radius: 9999px;
    cursor: pointer;
    transition: background 0.14s ease, color 0.14s ease;
  }
  .mode-btn:hover:not(:disabled) {
    color: var(--text-primary);
  }
  .mode-btn.active {
    background: var(--bg-highest, #282C2A);
    color: var(--accent);
  }
  .summary-metrics {
    margin-top: 16px;
    padding-top: 14px;
    border-top: 1px solid var(--border-subtle, #262A28);
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 14px;
  }
  .metric-cell {
    display: flex;
    flex-direction: column;
    gap: 4px;
  }
  .metric-cell strong {
    font-size: 14px;
    color: var(--text-primary);
  }

  .stages-strip {
    display: grid;
    grid-template-columns: 1.25fr 0.75fr 1.8fr;
    gap: 12px;
  }
  .stage-box {
    background: var(--bg-elevated, #1E2120);
    border: 1px solid var(--border-subtle, #262A28);
    border-radius: var(--radius-md);
    padding: 12px 14px;
  }
  .stage-box-head {
    margin-bottom: 10px;
  }
  .stage-chips {
    display: flex;
    gap: 6px;
    flex-wrap: wrap;
  }
  .phase-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 6px 11px;
    border-radius: 9999px;
    border: 1px solid var(--border-subtle, #262A28);
    background: var(--bg-surface, #151716);
    color: var(--text-primary);
    font-family: var(--font-sans);
    font-size: 12px;
    font-weight: 500;
    cursor: pointer;
    transition: border-color 0.14s ease, background 0.14s ease, color 0.14s ease;
  }
  .phase-pill:hover {
    border-color: var(--accent);
  }
  .phase-pill.done {
    background: var(--status-pass-bg);
    border-color: rgba(0, 255, 194, 0.28);
    color: var(--status-pass);
  }
  .phase-pill.current {
    border-color: var(--accent);
    background: var(--accent);
    color: var(--accent-ink);
    font-weight: 700;
  }
  .phase-pill-code {
    font-size: 11px;
    font-weight: 700;
  }
  .phase-check {
    color: var(--status-pass);
    font-weight: 700;
  }

  .overview-lower {
    margin-top: 16px;
    display: grid;
    grid-template-columns: 300px 1fr;
    gap: 16px;
    align-items: start;
  }
  .district-list {
    display: flex;
    flex-direction: column;
    gap: 10px;
  }
  .district-card {
    padding: 12px 14px;
    border: 1px solid var(--border-subtle, #262A28);
    border-radius: var(--radius-sm);
    background: var(--bg-elevated, #1E2120);
  }
  .district-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    margin-bottom: 8px;
    font-size: 14px;
    color: var(--text-primary);
  }
  .mem-track {
    height: 6px;
    border-radius: 9999px;
    background: var(--border-subtle, #262A28);
    overflow: hidden;
  }
  .mem-fill {
    height: 100%;
    background: var(--status-pass);
    border-radius: 9999px;
  }
  .mem-fill.warn {
    background: var(--status-warn);
  }
  .district-meta {
    margin-top: 6px;
    display: flex;
    justify-content: space-between;
    font-size: 11px;
    color: var(--text-secondary);
  }

  .gallery-tabs {
    display: inline-flex;
    gap: 4px;
    flex-wrap: wrap;
    background: var(--bg-elevated, #1E2120);
    padding: 4px;
    border-radius: 9999px;
    border: 1px solid var(--border-subtle, #262A28);
  }
  .tab-pill {
    border: none;
    background: transparent;
    color: var(--text-secondary);
    font-family: var(--font-sans);
    font-size: 12px;
    font-weight: 600;
    padding: 5px 12px;
    border-radius: 9999px;
    cursor: pointer;
    transition: background 0.14s ease, color 0.14s ease;
  }
  .tab-pill:hover {
    color: var(--text-primary);
  }
  .tab-pill.active {
    background: var(--accent);
    color: var(--accent-ink);
    font-weight: 700;
  }

  .gallery-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 12px;
  }
  .deliverable-card {
    border: 1px solid var(--border-subtle, #262A28);
    border-radius: var(--radius-md);
    background: var(--bg-elevated, #1E2120);
    overflow: hidden;
    display: flex;
    flex-direction: column;
    padding: 0;
    text-align: left;
    cursor: pointer;
    transition: border-color 0.14s ease, transform 0.12s ease;
  }
  .deliverable-card:hover {
    border-color: var(--accent);
    transform: translateY(-1px);
  }
  .deliv-thumb {
    width: 100%;
    height: 100px;
    background: #0D0F0E;
    color: #F2F5F3;
    border-bottom: 1px solid var(--border-subtle, #262A28);
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
  }
  .thumb-img {
    width: 100%;
    height: 100%;
    object-fit: cover;
  }
  .thumb-palette {
    display: flex;
    width: 100%;
    height: 100%;
  }
  .thumb-code {
    margin: 0;
    padding: 10px 12px;
    font-size: 10px;
    color: #00FFC2;
    line-height: 1.45;
    width: 100%;
  }
  .thumb-blueprint {
    width: 100%;
    height: 100%;
    display: flex;
    align-items: center;
    justify-content: center;
    position: relative;
    font-size: 10px;
    background-image:
      linear-gradient(to right, rgba(0, 255, 194, 0.06) 1px, transparent 1px),
      linear-gradient(to bottom, rgba(0, 255, 194, 0.06) 1px, transparent 1px);
    background-size: 18px 18px;
  }
  .bp-label {
    position: relative;
    z-index: 1;
    background: rgba(13, 15, 14, 0.88);
    padding: 2px 8px;
    border-radius: 9999px;
    border: 1px solid #262A28;
    color: #F2F5F3;
  }
  .bp-box {
    position: absolute;
    border: 1.5px solid #00FFC2;
    width: 72px;
    height: 44px;
    top: 28px;
    left: 24%;
  }
  .bp-box.c {
    border-color: #ECB2FF;
    width: 38px;
    height: 26px;
    top: 38px;
    left: 48%;
  }
  .thumb-ortho {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 4px;
    font-size: 12px;
    padding: 0 10px;
    text-align: center;
  }
  .thumb-ver {
    color: #00FFC2;
    font-weight: 700;
  }
  .thumb-dims {
    font-size: 11px;
    color: #E5E2E1;
  }
  .deliv-footer {
    width: 100%;
    padding: 12px 14px;
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 8px;
  }
  .deliv-title {
    margin: 0;
    font-family: var(--font-sans);
    font-size: 13px;
    font-weight: 600;
    line-height: 1.4;
    color: var(--text-primary);
  }

  @media (max-width: 1120px) {
    .stages-strip,
    .overview-lower {
      grid-template-columns: 1fr;
    }
    .gallery-grid {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
  }
  @media (max-width: 680px) {
    .summary-metrics,
    .gallery-grid {
      grid-template-columns: 1fr;
    }
  }
</style>
