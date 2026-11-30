<script>
  import { onMount } from 'svelte';
  import { rpc } from '../lib/rpc.js';
  import { STUDIO_STAGES, FALLBACK_PHASES, getPhaseGuide } from '../lib/studioData.js';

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
  let showCreate = $state(false);
  let newProjSlug = $state('');
  let newProjTitle = $state('');
  let newProjMode = $state('production');
  let busy = $state(false);

  let state = $derived(pipelineData?.state);
  let phases = $derived(pipelineData?.phases?.length ? pipelineData.phases : FALLBACK_PHASES);
  let currentPhaseIdx = $derived(
    Math.max(0, phases.findIndex((p) => p.id === state?.phase))
  );
  let currentPhaseObj = $derived(phases[currentPhaseIdx] || phases[0]);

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
    busy = true;
    try {
      await rpc('pipeline.set_mode', { mode });
      notify(`Mode basculé sur ${mode}.`);
      await onRefresh();
    } catch (e) {
      notify(e.message, true);
    } finally {
      busy = false;
    }
  }

  async function createProject(e) {
    e.preventDefault();
    busy = true;
    try {
      await rpc('project.create', {
        slug: newProjSlug.trim().toLowerCase(),
        title: newProjTitle.trim() || newProjSlug.trim(),
        mode: newProjMode
      });
      showCreate = false;
      newProjSlug = '';
      newProjTitle = '';
      notify('Nouveau projet créé et activé.');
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

<!-- 1. Project Identity Hero Card -->
<section class="panel hero-card">
  <div class="hero-top">
    <div class="hero-info">
      <div class="hero-title-row">
        <h1>{state?.title || 'Neo-Kyoto — Quartier Esplanade'}</h1>
        {#if health}
          <span class="badge mono">UEFN {health.uefn_version}</span>
        {/if}
        <span class="badge pass">Mode : {state?.mode === 'prototype' ? 'Prototype' : 'Production'}</span>
        {#if currentPhaseObj}
          <span class="badge accent">Phase {currentPhaseObj.code} en cours</span>
        {/if}
      </div>
      <p class="hero-pitch">
        Un quartier esplanade brutaliste et chaleureux où le joueur enchaîne escalade, grappin et activation de balises sous contrainte de rythme.
      </p>
    </div>

    <div class="hero-cta-group">
      <button
        id="btn-resume-step"
        class="btn btn-primary"
        onclick={() => onJumpToStep(currentPhaseObj?.id)}
      >
        Reprendre à l'étape {currentPhaseObj?.code || '0'} →
      </button>
      <div class="hero-secondary-actions">
        <button
          class="btn btn-sm"
          onclick={() => toggleMode(state?.mode === 'production' ? 'prototype' : 'production')}
          disabled={busy}
        >
          Basculer {state?.mode === 'production' ? 'Prototype' : 'Production'}
        </button>
        <button class="btn btn-sm" onclick={() => (showCreate = !showCreate)}>
          {showCreate ? 'Fermer' : '+ Nouveau projet'}
        </button>
      </div>
    </div>
  </div>

  {#if showCreate}
    <form class="create-inline" onsubmit={createProject}>
      <div class="grid-3">
        <div class="field">
          <label for="ov-slug">Slug du projet</label>
          <input id="ov-slug" class="input mono" bind:value={newProjSlug} placeholder="ex: cyber-market" required />
        </div>
        <div class="field">
          <label for="ov-title">Titre</label>
          <input id="ov-title" class="input" bind:value={newProjTitle} placeholder="Cyber Market — Studio UEFN" required />
        </div>
        <div class="field">
          <label for="ov-mode">Mode</label>
          <select id="ov-mode" class="select" bind:value={newProjMode}>
            <option value="production">Production (0 → 9)</option>
            <option value="prototype">Prototype / Jam</option>
          </select>
        </div>
      </div>
      <button type="submit" class="btn btn-primary btn-sm" disabled={busy}>Initialiser en Phase 0</button>
    </form>
  {/if}

  <div class="hero-metrics">
    <div class="metric-cell">
      <span class="section-label">Verbe principal</span>
      <strong>Grappiner &amp; Glisser</strong>
    </div>
    <div class="metric-cell">
      <span class="section-label">Durée cible</span>
      <strong class="mono">8–12 min</strong>
    </div>
    <div class="metric-cell">
      <span class="section-label">Portes validées</span>
      <strong class="mono">{Object.keys(state?.gates || {}).length} / 9 signées</strong>
    </div>
    <div class="metric-cell">
      <span class="section-label">Mémoire quartiers</span>
      <strong class="mono">
        {totalMemoryKb.toLocaleString('fr-FR')} / {totalBudgetKb.toLocaleString('fr-FR')} Ko
        <span class="badge pass" style="margin-left:6px;">{memPct}%</span>
      </strong>
    </div>
  </div>
</section>

<!-- 2. Global Pipeline Strip (0 -> 9 grouped in 3 stages) -->
<section class="panel" style="margin-top:16px;">
  <div class="panel-header" style="margin-bottom:12px;">
    <div>
      <span class="section-label">Pipeline architectural · Phases 0 → 9</span>
    </div>
    <div class="legend-row">
      <span class="legend-item"><span class="dot pass"></span> Validé</span>
      <span class="legend-item"><span class="dot accent"></span> En cours</span>
      <span class="legend-item"><span class="dot muted"></span> À venir</span>
    </div>
  </div>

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
              class="phase-pill"
              class:current={isCurrent}
              class:done={isDone}
              onclick={() => onJumpToStep(ph.id)}
            >
              <span class="mono phase-pill-code">{ph.code}</span>
              <span class="phase-pill-label">{guide.shortLabel}</span>
              {#if isDone}
                <span class="phase-check">✓</span>
              {:else if isCurrent}
                <span class="phase-live-dot"></span>
              {/if}
            </button>
          {/each}
        </div>
      </div>
    {/each}
  </div>
</section>

<!-- 3. Lower Two-Column Section: Districts & Unified Gallery -->
<div class="overview-lower">
  <!-- Left: Districts & Memory -->
  <section class="panel">
    <div class="panel-header">
      <div>
        <h2 class="panel-title">Quartiers &amp; Budget Mémoire</h2>
        <p class="panel-subtitle">Données temps réel des plans 4 couches</p>
      </div>
      <span class="badge pass">{memPct}% alloué</span>
    </div>

    <div class="district-list">
      {#each districts as dist}
        {@const pct = dist.memory_budget_kb > 0 ? Math.min(100, Math.round((dist.estimated_memory_kb / dist.memory_budget_kb) * 100)) : 0}
        <div class="district-card">
          <div class="district-top">
            <div>
              <div class="section-label">{dist.id}</div>
              <strong>{dist.label}</strong>
            </div>
            <span class="badge {dist.verdict === 'PASS' ? 'pass' : 'fail'}">{dist.verdict}</span>
          </div>
          <div class="mem-track">
            <div class="mem-fill" class:warn={pct > 80} style="width:{pct}%;"></div>
          </div>
          <div class="district-meta mono">
            <span>{dist.estimated_memory_kb} / {dist.memory_budget_kb} Ko</span>
            <span>{pct}%</span>
          </div>
        </div>
      {:else}
        <div class="district-card">
          <div class="section-label">Aucun plan trouvé</div>
          <p class="panel-subtitle">Créez ou sélectionnez un plan dans l'étape 2A.</p>
        </div>
      {/each}
    </div>

    <div class="hlod-note">
      Seuil d'alerte mémoire surveillé automatiquement par le script <code class="mono">plan.check</code> avant chaque envoi Outbox.
    </div>
  </section>

  <!-- Right: Unified Deliverables Gallery -->
  <section class="panel">
    <div class="panel-header">
      <div>
        <h2 class="panel-title">Galerie unifiée des livrables</h2>
        <p class="panel-subtitle">Cliquez sur n'importe quelle fiche IA pour modifier, remplacer ou verrouiller.</p>
      </div>
      <div class="gallery-tabs">
        <button class="tab-pill" class:active={galleryFilter === 'all'} onclick={() => (galleryFilter = 'all')}>
          Tout ({deliverables.length})
        </button>
        <button class="tab-pill" class:active={galleryFilter === 'textes'} onclick={() => (galleryFilter = 'textes')}>
          Textes &amp; Brief ({deliverables.filter((d) => d.galleryType === 'textes').length})
        </button>
        <button class="tab-pill" class:active={galleryFilter === 'plans'} onclick={() => (galleryFilter = 'plans')}>
          Plans 2D ({deliverables.filter((d) => d.galleryType === 'plans').length})
        </button>
        <button class="tab-pill" class:active={galleryFilter === 'feuilles'} onclick={() => (galleryFilter = 'feuilles')}>
          Feuilles &amp; Images ({deliverables.filter((d) => d.galleryType === 'feuilles').length})
        </button>
      </div>
    </div>

    <div class="gallery-grid">
      {#each filteredDeliverables as item}
        <article class="deliverable-card">
          <div class="deliv-thumb">
            <div class="deliv-thumb-badges">
              <span class="thumb-phase mono">Phase {item.phaseCode}</span>
              <span class="badge {item.status === 'locked' || item.status === 'validated' ? 'pass' : item.status === 'review' ? 'warn' : ''}">
                {item.status === 'locked' ? 'Verrouillé ✓' : item.status === 'validated' ? 'Validé ✓' : item.status === 'review' ? 'À valider' : 'Brouillon'}
              </span>
            </div>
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
                <span class="mono">GRILLE 512 uu</span>
              </div>
            {:else}
              <div class="thumb-ortho mono">
                <span>{item.version}</span>
                {#if item.dimensions?.l}
                  <span>{item.dimensions.l}×{item.dimensions.h} cm</span>
                {/if}
              </div>
            {/if}
          </div>

          <div class="deliv-body">
            <h3>{item.title}</h3>
            <p>{item.subtitle}</p>
          </div>

          <div class="deliv-actions">
            <button class="btn btn-ghost btn-sm" onclick={() => onEditDeliverable(item)}>
              Modifier / Remplacer
            </button>
            <button
              class="btn btn-sm"
              onclick={() => {
                const target = phases.find((p) => p.code === item.phaseCode);
                onJumpToStep(target?.id || currentPhaseObj?.id);
              }}
            >
              Voir étape {item.phaseCode}
            </button>
          </div>
        </article>
      {/each}
    </div>
  </section>
</div>

<style>
  .hero-top {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 20px;
    flex-wrap: wrap;
  }
  .hero-info {
    flex: 1;
    min-width: 280px;
  }
  .hero-title-row {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
  }
  .hero-title-row h1 {
    margin: 0;
    font-size: 22px;
    font-weight: 700;
    letter-spacing: -0.02em;
  }
  .hero-pitch {
    margin: 8px 0 0;
    color: var(--text-secondary);
    max-width: 680px;
    font-size: 14px;
  }
  .hero-cta-group {
    display: flex;
    flex-direction: column;
    align-items: flex-end;
    gap: 8px;
  }
  .hero-secondary-actions {
    display: flex;
    gap: 6px;
  }
  .create-inline {
    margin-top: 16px;
    padding: 14px;
    background: var(--bg-elevated);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
  }
  .hero-metrics {
    margin-top: 18px;
    padding-top: 16px;
    border-top: 1px solid var(--border-subtle);
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 14px;
  }
  .metric-cell {
    display: flex;
    flex-direction: column;
    gap: 3px;
  }
  .metric-cell strong {
    font-size: 14px;
  }
  .legend-row {
    display: flex;
    gap: 14px;
    font-size: 11px;
    color: var(--text-secondary);
  }
  .legend-item {
    display: inline-flex;
    align-items: center;
    gap: 5px;
  }
  .dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
  }
  .dot.pass { background: var(--status-pass); }
  .dot.accent { background: var(--accent); }
  .dot.muted { background: var(--border-strong); }

  .stages-strip {
    display: grid;
    grid-template-columns: 1.25fr 0.75fr 1.8fr;
    gap: 12px;
  }
  .stage-box {
    background: var(--bg-elevated);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    padding: 10px 12px;
  }
  .stage-box-head {
    margin-bottom: 8px;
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
    padding: 6px 9px;
    border-radius: var(--radius-sm);
    border: 1px solid var(--border-subtle);
    background: var(--bg-surface);
    color: var(--text-primary);
    font-size: 12px;
    cursor: pointer;
    transition: border-color 0.14s ease, background 0.14s ease;
  }
  .phase-pill:hover {
    border-color: var(--border-strong);
  }
  .phase-pill.done {
    border-color: rgba(29, 127, 84, 0.3);
  }
  .phase-pill.current {
    border-color: var(--accent);
    background: var(--accent-soft);
    color: var(--accent);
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
  .phase-live-dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: var(--accent);
  }

  .overview-lower {
    margin-top: 16px;
    display: grid;
    grid-template-columns: 340px 1fr;
    gap: 16px;
    align-items: start;
  }
  .district-list {
    display: flex;
    flex-direction: column;
    gap: 10px;
  }
  .district-card {
    padding: 12px;
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    background: var(--bg-canvas);
  }
  .district-top {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 8px;
    margin-bottom: 8px;
  }
  .mem-track {
    height: 6px;
    border-radius: 99px;
    background: var(--border-subtle);
    overflow: hidden;
  }
  .mem-fill {
    height: 100%;
    background: var(--status-pass);
    border-radius: 99px;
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
  .hlod-note {
    margin-top: 12px;
    padding: 10px 12px;
    border-radius: var(--radius-sm);
    background: var(--bg-elevated);
    font-size: 12px;
    color: var(--text-secondary);
  }

  .gallery-tabs {
    display: inline-flex;
    gap: 4px;
    flex-wrap: wrap;
    background: var(--bg-elevated);
    padding: 3px;
    border-radius: var(--radius-sm);
    border: 1px solid var(--border-subtle);
  }
  .tab-pill {
    border: none;
    background: transparent;
    color: var(--text-secondary);
    font-size: 12px;
    font-weight: 600;
    padding: 5px 10px;
    border-radius: 5px;
    cursor: pointer;
  }
  .tab-pill.active {
    background: var(--bg-surface);
    color: var(--text-primary);
    box-shadow: 0 1px 2px rgba(0, 0, 0, 0.06);
  }
  .gallery-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 14px;
  }
  .deliverable-card {
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    background: var(--bg-surface);
    overflow: hidden;
    display: flex;
    flex-direction: column;
  }
  .deliv-thumb {
    position: relative;
    height: 112px;
    background: #17191C;
    color: #ECEAE4;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
  }
  .deliv-thumb-badges {
    position: absolute;
    top: 8px;
    left: 8px;
    right: 8px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    z-index: 2;
  }
  .thumb-phase {
    font-size: 10px;
    padding: 2px 6px;
    border-radius: 4px;
    background: rgba(23, 25, 28, 0.85);
    color: #ECEAE4;
    border: 1px solid rgba(255, 255, 255, 0.14);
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
    margin: 26px 0 0;
    padding: 8px 10px;
    font-size: 10px;
    color: #9AF6C1;
    line-height: 1.4;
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
    color: #9BA1A8;
  }
  .bp-box {
    position: absolute;
    border: 1.5px solid var(--layer-a);
    width: 70px;
    height: 44px;
    top: 38px;
    left: 28%;
  }
  .bp-box.c {
    border-color: var(--layer-c);
    width: 36px;
    height: 26px;
    top: 48px;
    left: 48%;
  }
  .thumb-ortho {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 4px;
    font-size: 11px;
    color: #9BA1A8;
    margin-top: 16px;
  }
  .deliv-body {
    padding: 12px;
    flex: 1;
  }
  .deliv-body h3 {
    margin: 0;
    font-size: 13px;
    font-weight: 700;
  }
  .deliv-body p {
    margin: 4px 0 0;
    font-size: 12px;
    color: var(--text-secondary);
  }
  .deliv-actions {
    padding: 8px 10px;
    border-top: 1px solid var(--border-subtle);
    background: var(--bg-canvas);
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 6px;
  }

  @media (max-width: 1120px) {
    .stages-strip {
      grid-template-columns: 1fr;
    }
    .overview-lower {
      grid-template-columns: 1fr;
    }
    .gallery-grid {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
  }
  @media (max-width: 680px) {
    .hero-metrics, .gallery-grid {
      grid-template-columns: 1fr;
    }
    .hero-cta-group {
      align-items: flex-start;
    }
  }
</style>
