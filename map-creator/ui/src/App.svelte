<script>
  import { onMount } from 'svelte';
  import { rpc, connectEventStream, onServerEvent, onWsStatus } from './lib/rpc.js';
  import { applyThemeFromConfig, THEME_PRESETS } from './lib/theme.js';
  import { attachShortcuts } from './lib/shortcuts.js';
  import { loadStudioDeliverables, saveStudioDeliverables } from './lib/studioData.js';

  import OverviewStudio from './components/OverviewStudio.svelte';
  import GuidedStepStudio from './components/GuidedStepStudio.svelte';
  import DeliverableModal from './components/DeliverableModal.svelte';
  import TechDrawer from './components/TechDrawer.svelte';

  // Studio 2-mode switch: 'overview' (Vue Globale) | 'guided' (Étape par Étape)
  let studioMode = $state('overview');
  let selectedPhaseId = $state(null);

  // Tech Drawer ("Capot technique")
  let techDrawerOpen = $state(false);
  let techDrawerTab = $state('overview');

  // Deliverable Edit / Replace Modal
  let editingDeliverable = $state(null);
  let deliverables = $state(loadStudioDeliverables('neo-kyoto-slice'));

  // Core Rust App Server state
  let wsStatus = $state('connecting');
  let health = $state(null);
  let fullConfig = $state(null);
  let projects = $state([]);
  let activeProject = $state('neo-kyoto-slice');
  let pipelineData = $state(null);
  let pendingApprovals = $state([]);
  let toast = $state(null);
  let toastTimer = null;

  let isDarkTheme = $derived(fullConfig?.app?.theme?.preset === 'ardoise-studio');

  function notify(message, isError = false) {
    toast = { message, isError };
    if (toastTimer) clearTimeout(toastTimer);
    toastTimer = setTimeout(() => {
      toast = null;
    }, 4200);
  }

  async function refreshAll() {
    try {
      const [h, cfg, prj, pipe, pend] = await Promise.all([
        rpc('system.health'),
        rpc('config.get'),
        rpc('project.list'),
        rpc('pipeline.state'),
        rpc('permissions.pending')
      ]);
      health = h;
      fullConfig = cfg;
      projects = prj.projects || [];
      activeProject = prj.active || h.active_project;
      pipelineData = pipe;
      pendingApprovals = pend.pending || [];
      if (!selectedPhaseId && pipe?.state?.phase) {
        selectedPhaseId = pipe.state.phase;
      }
      if (cfg?.app?.theme) {
        applyThemeFromConfig(cfg.app.theme);
      }
      // Sync lock status from Rust state onto studio deliverables
      const locks = pipe?.state?.locks || {};
      const loaded = loadStudioDeliverables(activeProject).map((d) =>
        locks[d.path] ? { ...d, status: 'locked' } : d
      );
      deliverables = loaded;
    } catch (e) {
      notify(`Connexion au cœur Rust : ${e.message}`, true);
    }
  }

  async function switchProject(slug) {
    try {
      await rpc('project.select', { slug });
      activeProject = slug;
      selectedPhaseId = null;
      deliverables = loadStudioDeliverables(slug);
      notify(`Projet actif : ${slug}`);
      await refreshAll();
    } catch (e) {
      notify(e.message, true);
    }
  }

  async function resolveApproval(approvalId, approved) {
    try {
      await rpc('permissions.resolve', { approval_id: approvalId, approved });
      pendingApprovals = pendingApprovals.filter((a) => a.approval_id !== approvalId);
      notify(approved ? 'Permission accordée.' : 'Permission refusée.');
    } catch (e) {
      notify(e.message, true);
    }
  }

  async function quickToggleTheme() {
    if (!fullConfig?.app) {
      const nextPreset = isDarkTheme ? 'atelier-clair' : 'ardoise-studio';
      applyThemeFromConfig({ vars: THEME_PRESETS[nextPreset].vars });
      return;
    }
    const nextPreset = isDarkTheme ? 'atelier-clair' : 'ardoise-studio';
    const nextApp = structuredClone(fullConfig.app);
    nextApp.theme.preset = nextPreset;
    nextApp.theme.vars = { ...THEME_PRESETS[nextPreset].vars };
    applyThemeFromConfig(nextApp.theme);
    try {
      await rpc('config.update_app', nextApp);
      fullConfig = { ...fullConfig, app: nextApp };
    } catch (e) {
      notify(e.message, true);
    }
  }

  function jumpToStep(phaseId) {
    if (phaseId) selectedPhaseId = phaseId;
    studioMode = 'guided';
  }

  function openTechDrawer(tab = 'overview') {
    techDrawerTab = tab;
    techDrawerOpen = true;
  }

  function handleSaveDeliverable(updated) {
    deliverables = deliverables.map((d) => (d.id === updated.id ? updated : d));
    saveStudioDeliverables(activeProject, deliverables);
  }

  function handleAddDeliverable(created) {
    deliverables = [created, ...deliverables];
    saveStudioDeliverables(activeProject, deliverables);
  }

  async function handleLockDeliverable(updated) {
    handleSaveDeliverable({ ...updated, status: 'locked' });
    try {
      await rpc('pipeline.lock_deliverable', {
        path: updated.path,
        citation: `Validé et verrouillé par l'auteur : ${updated.title} (${updated.version}).`
      });
      notify(`« ${updated.title} » validé et verrouillé dans le cœur Rust.`);
      await refreshAll();
    } catch {
      notify(`« ${updated.title} » validé et verrouillé dans le Studio.`);
    }
  }

  onMount(() => {
    refreshAll();
    connectEventStream();

    const offStatus = onWsStatus((st) => {
      wsStatus = st;
    });

    const offEvents = onServerEvent((ev) => {
      if (ev.type === 'permission.requested' && ev.payload) {
        pendingApprovals = [...pendingApprovals, ev.payload];
        notify(`Approbation requise : ${ev.payload.action} (${ev.payload.target})`);
      } else if (ev.type === 'permission.resolved' && ev.payload) {
        pendingApprovals = pendingApprovals.filter((a) => a.approval_id !== ev.payload.approval_id);
      } else if (['state.changed', 'gate.approved', 'validation.completed', 'config.updated'].includes(ev.type)) {
        refreshAll();
      }
    });

    const offKeys = attachShortcuts(
      () => fullConfig?.app?.shortcuts,
      {
        nav_pipeline: () => (studioMode = 'overview'),
        nav_plan: () => {
          const p2a = pipelineData?.phases?.find((p) => p.code === '2A');
          jumpToStep(p2a?.id || '2A_PLANS');
        },
        nav_outbox: () => openTechDrawer('outbox'),
        nav_memory: () => openTechDrawer('memory'),
        nav_proofs: () => openTechDrawer('proofs'),
        nav_agent: () => openTechDrawer('agent'),
        nav_settings: () => openTechDrawer('settings'),
        toggle_theme: () => quickToggleTheme(),
        run_validators: async () => {
          openTechDrawer('proofs');
          try {
            const r = await rpc('validators.run', { golden_only: false });
            notify(`Validateurs : ${r.verdict}`, r.verdict !== 'PASS');
            refreshAll();
          } catch (e) {
            notify(e.message, true);
          }
        }
      }
    );

    return () => {
      offStatus();
      offEvents();
      offKeys();
    };
  });
</script>

<div class="studio-shell">
  <!-- Unified 56px Topbar -->
  <header class="studio-topbar">
    <div class="topbar-brand-group">
      <span class="brand-mark">MC</span>
      <span class="brand-name">Map Creator</span>
      <span class="brand-version">v3</span>
      <span class="topbar-divider"></span>
      <select
        id="topbar-project-select"
        class="project-picker"
        aria-label="Projet UEFN actif"
        value={activeProject}
        onchange={(e) => switchProject(e.target.value)}
      >
        {#each projects.length ? projects : [activeProject] as slug}
          <option value={slug}>{slug}</option>
        {/each}
      </select>
    </div>

    <!-- Center 2-Mode Switch -->
    <div class="mode-pill-switch" role="tablist" aria-label="Mode du studio">
      <button
        id="mode-overview"
        role="tab"
        aria-selected={studioMode === 'overview'}
        class="mode-pill-btn"
        class:active={studioMode === 'overview'}
        onclick={() => (studioMode = 'overview')}
      >
        Vue Globale
      </button>
      <button
        id="mode-guided"
        role="tab"
        aria-selected={studioMode === 'guided'}
        class="mode-pill-btn"
        class:active={studioMode === 'guided'}
        onclick={() => (studioMode = 'guided')}
      >
        Étape par Étape
      </button>
    </div>

    <!-- Right Controls: Clair/Sombre + Capot technique -->
    <div class="topbar-actions">
      <button
        id="btn-theme-toggle"
        class="theme-toggle-pill"
        onclick={quickToggleTheme}
        aria-label="Basculer thème clair / sombre"
      >
        <span class="theme-opt" class:active={!isDarkTheme}>Clair</span>
        <span class="theme-opt" class:active={isDarkTheme}>Sombre</span>
      </button>

      <button
        id="btn-tech-drawer"
        class="tech-drawer-trigger"
        class:active={techDrawerOpen}
        onclick={() => openTechDrawer('overview')}
      >
        <span class="status-dot {wsStatus === 'connected' ? 'online' : ''}"></span>
        <span>Capot technique</span>
        {#if pendingApprovals.length > 0}
          <span class="count-pill">{pendingApprovals.length}</span>
        {/if}
      </button>
    </div>
  </header>

  <!-- Pending Human Approval Alert Strip (always visible if an agent asks permission) -->
  {#if pendingApprovals.length > 0}
    <div class="approval-bar" role="alert">
      <div>
        <strong>{pendingApprovals.length} permission(s) en attente :</strong>
        <span class="mono">{pendingApprovals[0].action}</span> sur <span class="mono">{pendingApprovals[0].target}</span>
      </div>
      <div style="display:flex; gap:8px;">
        <button class="btn btn-pass btn-sm" onclick={() => resolveApproval(pendingApprovals[0].approval_id, true)}>
          Autoriser
        </button>
        <button class="btn btn-danger btn-sm" onclick={() => resolveApproval(pendingApprovals[0].approval_id, false)}>
          Refuser
        </button>
        <button class="btn btn-sm" onclick={() => openTechDrawer('overview')}>
          Détails
        </button>
      </div>
    </div>
  {/if}

  <!-- Main Workspace -->
  <main class="studio-main">
    {#if studioMode === 'overview'}
      <OverviewStudio
        {pipelineData}
        {health}
        {deliverables}
        {activeProject}
        onJumpToStep={jumpToStep}
        onEditDeliverable={(item) => (editingDeliverable = item)}
        onRefresh={refreshAll}
        {notify}
      />
    {:else}
      <GuidedStepStudio
        {pipelineData}
        {activeProject}
        {selectedPhaseId}
        {deliverables}
        onSelectPhase={(pid) => (selectedPhaseId = pid)}
        onEditDeliverable={(item) => (editingDeliverable = item)}
        onQuickValidateDeliverable={handleLockDeliverable}
        onAddDeliverable={handleAddDeliverable}
        onOpenTechDrawer={openTechDrawer}
        onRefresh={refreshAll}
        {notify}
      />
    {/if}
  </main>

  <footer class="studio-footer">
    <div>
      Map Creator v3 · Studio UEFN
      {#if health}
        · MANIFEST {health.manifest_integrity} · UEFN {health.uefn_version} · MCP {health.mcp_mode}
      {/if}
    </div>
    <div>Unité Grille : 512 uu · Étage : 384 uu</div>
  </footer>
</div>

<!-- Deliverable Edit / Replace Modal -->
<DeliverableModal
  item={editingDeliverable}
  onClose={() => (editingDeliverable = null)}
  onSave={handleSaveDeliverable}
  onLock={handleLockDeliverable}
  {notify}
/>

<!-- Slide-Over Technical Drawer ("Capot technique") -->
<TechDrawer
  open={techDrawerOpen}
  initialTab={techDrawerTab}
  {activeProject}
  {wsStatus}
  {health}
  {fullConfig}
  {pipelineData}
  {pendingApprovals}
  onResolveApproval={resolveApproval}
  onConfigSaved={refreshAll}
  onRefresh={refreshAll}
  onClose={() => (techDrawerOpen = false)}
  {notify}
/>

{#if toast}
  <div class="toast" class:error={toast.isError} role="status">{toast.message}</div>
{/if}
