<script>
  import { onMount } from 'svelte';
  import { rpc, connectEventStream, onServerEvent, onWsStatus } from './lib/rpc.js';
  import { applyPresetById, getSavedPresetId } from './lib/theme.js';
  import { attachShortcuts } from './lib/shortcuts.js';
  import {
    FALLBACK_PHASES,
    getPhaseGuide,
    loadStudioDeliverables,
    saveStudioDeliverables
  } from './lib/studioData.js';

  import ProjectsHub from './components/ProjectsHub.svelte';
  import OverviewStudio from './components/OverviewStudio.svelte';
  import GuidedStepStudio from './components/GuidedStepStudio.svelte';
  import MemoryLibrary from './components/MemoryLibrary.svelte';
  import AgentConsole from './components/AgentConsole.svelte';
  import DeliverableModal from './components/DeliverableModal.svelte';
  import TechDrawer from './components/TechDrawer.svelte';

  // Top-level SYNAPSE pages: 'projects' | 'studio' | 'assets' | 'team'
  let activePage = $state('projects');
  // Inside 'studio' page: 'guided' (Parcours) | 'overview' (Vue globale)
  let studioMode = $state('guided');
  let selectedPhaseId = $state(null);

  // Tech Drawer ("Capot technique")
  let techDrawerOpen = $state(false);
  let techDrawerTab = $state('overview');

  // Deliverable Edit / Replace Modal
  let editingDeliverable = $state(null);
  let deliverables = $state(loadStudioDeliverables('neo-kyoto-slice'));

  // Theme preset state (default: SYNAPSE Obsidian from DESIGN.md)
  let themePreset = $state(getSavedPresetId());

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

  let phases = $derived(pipelineData?.phases?.length ? pipelineData.phases : FALLBACK_PHASES);

  let activeProjectTitle = $derived(
    pipelineData?.state?.title ||
      activeProject.replace(/-/g, ' ').replace(/\b\w/g, (c) => c.toUpperCase())
  );

  let currentPhaseObj = $derived(
    phases.find((p) => p.id === pipelineData?.state?.phase) || phases[0]
  );

  let currentPhaseGuide = $derived(getPhaseGuide(currentPhaseObj));

  function formatApprovalAction(action) {
    const map = {
      'uefn.write': 'Écrire des éléments dans UEFN',
      'outbox.dispatch': 'Envoyer un lot d’objets vers UEFN',
      'file.write': 'Modifier un fichier du projet',
      'shell.exec': 'Exécuter une commande locale',
      'project.create': 'Créer un nouveau projet UEFN',
      'gate.approve': 'Valider une porte de phase',
      'plan.upsert_item': 'Modifier le plan 2D',
      'mcp.call': 'Appeler un outil externe UEFN'
    };
    return map[action] || action || 'Action sensible';
  }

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
      const locks = pipe?.state?.locks || {};
      deliverables = loadStudioDeliverables(activeProject).map((d) =>
        locks[d.path] ? { ...d, status: 'locked' } : d
      );
    } catch (e) {
      notify(`Connexion au serveur local : ${e.message}`, true);
    }
  }

  async function openProjectInStudio(slug) {
    try {
      if (slug && slug !== activeProject) {
        await rpc('project.select', { slug });
        activeProject = slug;
        selectedPhaseId = null;
        deliverables = loadStudioDeliverables(slug);
      }
      studioMode = 'guided';
      activePage = 'studio';
      await refreshAll();
    } catch (e) {
      notify(e.message, true);
    }
  }

  async function resolveApproval(approvalId, approved) {
    try {
      await rpc('permissions.resolve', { approval_id: approvalId, approved });
      pendingApprovals = pendingApprovals.filter((a) => a.approval_id !== approvalId);
      notify(approved ? 'Autorisation accordée.' : 'Action refusée.');
    } catch (e) {
      notify(e.message, true);
    }
  }

  function cycleTheme() {
    const order = ['synapse-obsidian', 'ardoise-studio', 'atelier-clair'];
    const labels = {
      'synapse-obsidian': 'SYNAPSE Obsidian (défaut)',
      'ardoise-studio': 'Ardoise Studio',
      'atelier-clair': 'Atelier Clair'
    };
    const next = order[(order.indexOf(themePreset) + 1) % order.length];
    themePreset = next;
    applyPresetById(next);
    notify(`Thème actif : ${labels[next] || next}`);
  }

  function jumpToStep(phaseId) {
    if (phaseId) selectedPhaseId = phaseId;
    activePage = 'studio';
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
      notify(`« ${updated.title} » validé et verrouillé.`);
      await refreshAll();
    } catch {
      notify(`« ${updated.title} » validé et verrouillé dans le Studio.`);
    }
  }

  onMount(() => {
    applyPresetById(themePreset);
    refreshAll();
    connectEventStream();

    const offStatus = onWsStatus((st) => {
      wsStatus = st;
    });

    const offEvents = onServerEvent((ev) => {
      if (ev.type === 'permission.requested' && ev.payload) {
        pendingApprovals = [...pendingApprovals, ev.payload];
        notify(`Autorisation demandée : ${formatApprovalAction(ev.payload.action)}`);
      } else if (ev.type === 'permission.resolved' && ev.payload) {
        pendingApprovals = pendingApprovals.filter((a) => a.approval_id !== ev.payload.approval_id);
      } else if (['state.changed', 'gate.approved', 'validation.completed', 'config.updated'].includes(ev.type)) {
        refreshAll();
      }
    });

    const offKeys = attachShortcuts(
      () => fullConfig?.app?.shortcuts,
      {
        nav_pipeline: () => {
          activePage = 'studio';
          studioMode = 'overview';
        },
        nav_plan: () => {
          const p2a = pipelineData?.phases?.find((p) => p.code === '2A');
          jumpToStep(p2a?.id || '2A_PLANS');
        },
        nav_outbox: () => openTechDrawer('outbox'),
        nav_memory: () => (activePage = 'assets'),
        nav_proofs: () => openTechDrawer('proofs'),
        nav_agent: () => (activePage = 'team'),
        nav_settings: () => openTechDrawer('settings'),
        toggle_theme: () => cycleTheme(),
        run_validators: async () => {
          openTechDrawer('proofs');
          try {
            const r = await rpc('validators.run', { golden_only: false });
            notify(`Contrôles qualité : ${r.verdict}`, r.verdict !== 'PASS');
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
  <!-- Unified SYNAPSE Topbar (56px) -->
  <header class="studio-topbar">
    <div class="topbar-brand-group">
      <button type="button" class="brand-btn" onclick={() => (activePage = 'projects')}>
        <span class="brand-mark" aria-hidden="true">◈</span>
        <span class="brand-name">SYNAPSE</span>
      </button>
      {#if activePage === 'studio'}
        <span class="topbar-breadcrumb-sep" aria-hidden="true">/</span>
        <span class="topbar-breadcrumb-title" title={activeProjectTitle}>{activeProjectTitle}</span>
      {/if}
    </div>

    <!-- Primary Topbar Navigation -->
    <nav class="topbar-nav" aria-label="Navigation principale">
      <button
        type="button"
        id="nav-page-projects"
        class="nav-link-btn"
        class:active={activePage === 'projects'}
        onclick={() => (activePage = 'projects')}
      >
        <span>Projets</span>
      </button>
      <button
        type="button"
        id="nav-page-studio"
        class="nav-link-btn"
        class:active={activePage === 'studio'}
        onclick={() => (activePage = 'studio')}
      >
        <span>Studio</span>
      </button>
      <button
        type="button"
        id="nav-page-assets"
        class="nav-link-btn"
        class:active={activePage === 'assets'}
        onclick={() => (activePage = 'assets')}
      >
        <span>Bibliothèque</span>
      </button>
      <button
        type="button"
        id="nav-page-team"
        class="nav-link-btn"
        class:active={activePage === 'team'}
        onclick={() => (activePage = 'team')}
      >
        <span>Assistant IA</span>
      </button>
    </nav>

    <!-- Right Controls -->
    <div class="topbar-actions">
      <button
        type="button"
        id="btn-tech-drawer"
        class="tech-drawer-trigger"
        class:active={techDrawerOpen}
        onclick={() => openTechDrawer('overview')}
        title="Ouvrir le panneau Système (file d'envoi UEFN, contrôles, réglages)"
      >
        <span class="status-dot {wsStatus === 'connected' ? 'online' : ''}" aria-hidden="true"></span>
        <span>Système</span>
        {#if pendingApprovals.length > 0}
          <span class="count-pill" title="{pendingApprovals.length} approbation(s) en attente">
            {pendingApprovals.length}
          </span>
        {/if}
      </button>

      <button
        type="button"
        id="btn-theme-toggle"
        class="icon-circle-btn"
        onclick={cycleTheme}
        title="Changer de thème (Obsidian / Ardoise / Atelier clair)"
        aria-label="Changer de thème"
      >
        ◐
      </button>
    </div>
  </header>

  <!-- Pending Human Approval Alert Strip -->
  {#if pendingApprovals.length > 0}
    <div class="approval-bar" role="alert">
      <div class="approval-bar-text">
        <span class="badge ai">{pendingApprovals.length} validation{pendingApprovals.length > 1 ? 's' : ''} en attente</span>
        <span>
          L’équipe IA demande votre accord pour :
          <strong>{formatApprovalAction(pendingApprovals[0].action)}</strong>
        </span>
        {#if pendingApprovals[0].target}
          <span class="badge mono">{pendingApprovals[0].target}</span>
        {/if}
      </div>
      <div style="display:flex; gap:8px; flex-wrap:wrap;">
        <button type="button" class="btn btn-pass btn-sm" onclick={() => resolveApproval(pendingApprovals[0].approval_id, true)}>
          Autoriser
        </button>
        <button type="button" class="btn btn-danger-outline btn-sm" onclick={() => resolveApproval(pendingApprovals[0].approval_id, false)}>
          Refuser
        </button>
        <button type="button" class="btn btn-sm" onclick={() => openTechDrawer('overview')}>
          Voir les détails
        </button>
      </div>
    </div>
  {/if}

  <!-- Main Workspace -->
  <main class="studio-main">
    {#if activePage === 'projects'}
      <ProjectsHub
        {projects}
        {activeProject}
        {pipelineData}
        {health}
        {deliverables}
        onOpenProject={openProjectInStudio}
        onRefresh={refreshAll}
        {notify}
      />
    {:else if activePage === 'studio'}
      <!-- Minimal single-line Studio sub-bar: Title + Stage badge | Parcours / Vue globale -->
      <div class="studio-subbar">
        <div class="studio-subbar-left">
          <strong class="subbar-project-name" title={activeProjectTitle}>{activeProjectTitle}</strong>
          <span class="badge accent">Étape {currentPhaseGuide?.code || '0'}</span>
        </div>

        <div class="mode-pill-switch" role="tablist" aria-label="Mode du studio">
          <button
            type="button"
            id="mode-guided"
            role="tab"
            aria-selected={studioMode === 'guided'}
            class="mode-pill-btn"
            class:active={studioMode === 'guided'}
            onclick={() => (studioMode = 'guided')}
          >
            Parcours
          </button>
          <button
            type="button"
            id="mode-overview"
            role="tab"
            aria-selected={studioMode === 'overview'}
            class="mode-pill-btn"
            class:active={studioMode === 'overview'}
            onclick={() => (studioMode = 'overview')}
          >
            Vue globale
          </button>
        </div>
      </div>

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
    {:else if activePage === 'assets'}
      <MemoryLibrary {pipelineData} {notify} />
    {:else if activePage === 'team'}
      <AgentConsole
        appConfig={fullConfig?.app}
        {pendingApprovals}
        onResolveApproval={resolveApproval}
        {notify}
      />
    {/if}
  </main>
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

<style>
  .studio-subbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    margin-bottom: 20px;
    padding-bottom: 14px;
    border-bottom: 1px solid var(--border-subtle);
  }
  .studio-subbar-left {
    display: flex;
    align-items: center;
    gap: 10px;
    min-width: 0;
  }
  .subbar-project-name {
    font-size: 16px;
    font-weight: 700;
    color: var(--text-primary);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }
</style>
