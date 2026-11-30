<script>
  import { rpc } from '../lib/rpc.js';
  import OutboxView from './OutboxView.svelte';
  import ProofsCompatView from './ProofsCompatView.svelte';
  import SettingsView from './SettingsView.svelte';
  import PipelineView from './PipelineView.svelte';

  let {
    open,
    initialTab = 'overview',
    activeProject,
    wsStatus,
    health,
    fullConfig,
    pipelineData,
    pendingApprovals = [],
    onResolveApproval,
    onConfigSaved,
    onRefresh,
    onClose,
    notify
  } = $props();

  let activeTab = $state('overview');
  let quickJobs = $state([]);
  let quickVal = $state(null);
  let busyAction = $state(false);

  const DRAWER_TABS = [
    { id: 'overview', label: 'Résumé' },
    { id: 'outbox', label: 'Envoi UEFN' },
    { id: 'proofs', label: 'Qualité' },
    { id: 'settings', label: 'Réglages' }
  ];

  $effect(() => {
    if (open) {
      const target = initialTab === 'pipeline' ? 'proofs' : initialTab;
      activeTab = DRAWER_TABS.some((t) => t.id === target) ? target : 'overview';
      loadSummary();
    }
  });

  async function loadSummary() {
    try {
      const [ob, vs] = await Promise.all([
        rpc('outbox.list'),
        rpc('validators.status')
      ]);
      quickJobs = ob.jobs || [];
      quickVal = vs;
    } catch {
      // summary is best-effort
    }
  }

  async function runQuickValidators() {
    busyAction = true;
    try {
      const rep = await rpc('validators.run', { golden_only: false });
      notify(`Contrôles qualité : ${rep.verdict}`, rep.verdict !== 'PASS');
      await loadSummary();
      await onRefresh();
    } catch (e) {
      notify(e.message, true);
    } finally {
      busyAction = false;
    }
  }

  function handleKeydown(e) {
    if (open && e.key === 'Escape') onClose();
  }

  let pendingOutboxCount = $derived(quickJobs.filter((j) => j.status === 'pending').length);
  let goldenPassedCount = $derived(
    quickVal?.latest_report?.golden_results?.filter((g) => g.passed).length || 0
  );
  let goldenTotalCount = $derived(quickVal?.latest_report?.golden_total || 20);
</script>

<svelte:window onkeydown={handleKeydown} />

{#if open}
  <div class="drawer-backdrop">
    <button
      type="button"
      class="drawer-backdrop-close"
      aria-label="Fermer le panneau Système"
      onclick={onClose}
    ></button>

    <div
      class="tech-drawer"
      class:wide={activeTab !== 'overview'}
      role="dialog"
      aria-modal="true"
      aria-label="Système"
      tabindex="-1"
    >
      <header class="drawer-head">
        <div>
          <div class="drawer-title-row">
            <h2>Système</h2>
            {#if pendingApprovals.length > 0}
              <span class="badge warn">{pendingApprovals.length} à valider</span>
            {/if}
          </div>
          <div class="drawer-sub">
            <span class="status-dot {wsStatus === 'connected' ? 'online' : ''}"></span>
            <span>{wsStatus === 'connected' ? 'Connecté' : wsStatus}</span>
            {#if health}
              <span class="mono">· UEFN {health.uefn_version} · {health.mcp_mode === 'live' ? 'Live' : 'Simulateur'}</span>
            {/if}
          </div>
        </div>
        <button type="button" class="btn btn-ghost btn-sm" onclick={onClose} aria-label="Fermer">
          Fermer
        </button>
      </header>

      <nav class="drawer-tabs" aria-label="Onglets Système">
        {#each DRAWER_TABS as tabItem}
          <button
            type="button"
            class="pill-tab"
            class:active={activeTab === tabItem.id}
            onclick={() => (activeTab = tabItem.id)}
          >
            {tabItem.label}
          </button>
        {/each}
      </nav>

      <div class="drawer-body">
        {#if activeTab === 'overview'}
          <!-- 1. Autorisations -->
          <section class="tech-card" class:approval-card={pendingApprovals.length > 0}>
            <div class="tech-card-row">
              <div class="tech-card-info">
                <strong>Autorisations</strong>
                <span class="tech-status">
                  {#if pendingApprovals.length > 0}
                    {pendingApprovals[0].action} · <span class="mono">{pendingApprovals[0].target}</span>
                  {:else}
                    Aucune action sensible en attente.
                  {/if}
                </span>
              </div>
              {#if pendingApprovals.length > 0}
                <div class="head-actions">
                  <button
                    type="button"
                    class="btn btn-pass btn-sm"
                    onclick={() => onResolveApproval(pendingApprovals[0].approval_id, true)}
                  >
                    Autoriser
                  </button>
                  <button
                    type="button"
                    class="btn btn-danger-outline btn-sm"
                    onclick={() => onResolveApproval(pendingApprovals[0].approval_id, false)}
                  >
                    Refuser
                  </button>
                </div>
              {:else}
                <button type="button" class="btn btn-sm" onclick={() => (activeTab = 'settings')}>
                  Réglages →
                </button>
              {/if}
            </div>
          </section>

          <!-- 2. Envoi UEFN -->
          <section class="tech-card">
            <div class="tech-card-row">
              <div class="tech-card-info">
                <strong>Envoi UEFN</strong>
                <span class="tech-status">
                  {pendingOutboxCount} lot(s) en attente · {quickJobs.length} au total
                </span>
              </div>
              <button type="button" class="btn btn-primary btn-sm" onclick={() => (activeTab = 'outbox')}>
                Ouvrir →
              </button>
            </div>
          </section>

          <!-- 3. Contrôle Qualité -->
          <section class="tech-card">
            <div class="tech-card-row">
              <div class="tech-card-info">
                <strong>Contrôle Qualité</strong>
                <span class="tech-status">
                  {#if quickVal?.latest_report}
                    Intégrité {quickVal.manifest_integrity} · {goldenPassedCount}/{goldenTotalCount} tests OK
                  {:else}
                    Intégrité {quickVal?.manifest_integrity || 'OK'} · Batterie 20/20 prête
                  {/if}
                </span>
              </div>
              <button type="button" class="btn btn-sm" onclick={runQuickValidators} disabled={busyAction}>
                {busyAction ? 'Contrôle...' : 'Lancer →'}
              </button>
            </div>
          </section>
        {:else if activeTab === 'outbox'}
          <OutboxView {activeProject} {notify} />
        {:else if activeTab === 'proofs'}
          <ProofsCompatView {activeProject} {notify} />
          <details class="details-disclosure">
            <summary>Gestion avancée des verrous &amp; portes</summary>
            <div class="disclosure-inner">
              <PipelineView {pipelineData} {onRefresh} {notify} />
            </div>
          </details>
        {:else if activeTab === 'settings'}
          <SettingsView {fullConfig} {onConfigSaved} {notify} />
        {/if}
      </div>
    </div>
  </div>
{/if}

<style>
  .drawer-backdrop {
    position: fixed;
    inset: 0;
    background: rgba(8, 10, 9, 0.72);
    backdrop-filter: blur(4px);
    z-index: 80;
    display: flex;
    justify-content: flex-end;
  }
  .drawer-backdrop-close {
    flex: 1;
    border: none;
    background: transparent;
    cursor: pointer;
    padding: 0;
  }
  .tech-drawer {
    position: relative;
    width: 100%;
    max-width: 540px;
    height: 100vh;
    background: var(--bg-surface, #151716);
    border-left: 1px solid var(--border-strong);
    box-shadow: -16px 0 48px rgba(0, 0, 0, 0.5);
    display: flex;
    flex-direction: column;
    transition: max-width 0.18s ease;
  }
  .tech-drawer.wide {
    max-width: 960px;
  }
  .drawer-head {
    padding: 16px 22px;
    border-bottom: 1px solid var(--border-subtle);
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 12px;
    background: var(--bg-surface, #151716);
  }
  .drawer-title-row {
    display: flex;
    align-items: center;
    gap: 8px;
  }
  .drawer-head h2 {
    margin: 0;
    font-family: var(--font-sans);
    font-size: 18px;
    font-weight: 700;
    color: var(--text-primary);
  }
  .drawer-sub {
    margin-top: 4px;
    display: flex;
    align-items: center;
    gap: 7px;
    font-family: var(--font-sans);
    font-size: 12px;
    color: var(--text-secondary);
    flex-wrap: wrap;
  }
  .drawer-tabs {
    padding: 10px 22px;
    border-bottom: 1px solid var(--border-subtle);
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    flex-shrink: 0;
    background: var(--bg-canvas);
  }
  .pill-tab {
    border: 1px solid var(--border-subtle);
    background: var(--bg-elevated, #1E2120);
    color: var(--text-secondary);
    font-family: var(--font-sans);
    font-size: 13px;
    font-weight: 600;
    padding: 6px 14px;
    border-radius: 9999px;
    cursor: pointer;
    white-space: nowrap;
    transition: background 0.14s ease, color 0.14s ease, border-color 0.14s ease;
  }
  .pill-tab:hover {
    color: var(--text-primary);
    border-color: var(--border-strong);
  }
  .pill-tab.active {
    background: var(--accent);
    border-color: var(--accent);
    color: var(--accent-ink);
  }
  .drawer-body {
    flex: 1;
    overflow-y: auto;
    padding: 18px 22px;
    display: flex;
    flex-direction: column;
    gap: 12px;
    background: var(--bg-canvas);
  }
  .tech-card {
    background: var(--bg-surface, #151716);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 16px 18px;
  }
  .approval-card {
    border-color: var(--status-warn);
    background: var(--bg-elevated, #1E2120);
  }
  .tech-card-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    flex-wrap: wrap;
  }
  .tech-card-info {
    display: flex;
    flex-direction: column;
    gap: 3px;
    font-family: var(--font-sans);
    font-size: 15px;
    color: var(--text-primary);
  }
  .tech-status {
    font-size: 13px;
    color: var(--text-secondary);
  }
  .head-actions {
    display: flex;
    gap: 6px;
  }
  .disclosure-inner {
    margin-top: 12px;
  }
</style>
