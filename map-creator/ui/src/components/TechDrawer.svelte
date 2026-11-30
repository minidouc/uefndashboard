<script>
  import { rpc } from '../lib/rpc.js';
  import OutboxView from './OutboxView.svelte';
  import ProofsCompatView from './ProofsCompatView.svelte';
  import MemoryLibrary from './MemoryLibrary.svelte';
  import AgentConsole from './AgentConsole.svelte';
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
    pendingApprovals,
    onResolveApproval,
    onConfigSaved,
    onRefresh,
    onClose,
    notify
  } = $props();

  let activeTab = $state('overview');
  let quickJobs = $state([]);
  let quickVal = $state(null);
  let quickCompat = $state(null);
  let busyAction = $state(false);

  $effect(() => {
    if (open) {
      activeTab = initialTab || 'overview';
      loadSummary();
    }
  });

  async function loadSummary() {
    try {
      const [ob, vs, cm] = await Promise.all([
        rpc('outbox.list'),
        rpc('validators.status'),
        rpc('compat.status')
      ]);
      quickJobs = ob.jobs || [];
      quickVal = vs;
      quickCompat = cm;
    } catch {
      // summary is best-effort
    }
  }

  async function dispatchPending() {
    const firstPending = quickJobs.find((j) => j.status === 'pending');
    if (!firstPending) {
      notify('Aucun lot en attente (pending).');
      return;
    }
    busyAction = true;
    try {
      const rep = await rpc('outbox.dispatch', { job_id: firstPending.job_id, mode: health?.mcp_mode || 'simulator' });
      notify(`Lot '${firstPending.job_id}' → ${rep.job.status}`);
      await loadSummary();
    } catch (e) {
      notify(e.message, true);
    } finally {
      busyAction = false;
    }
  }

  async function runQuickValidators() {
    busyAction = true;
    try {
      const rep = await rpc('validators.run', { golden_only: false });
      notify(`Validateurs : ${rep.verdict}`, rep.verdict !== 'PASS');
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
</script>

<svelte:window onkeydown={handleKeydown} />

{#if open}
  <!-- svelte-ignore a11y_click_events_have_key_events, a11y_no_static_element_interactions -->
  <div class="drawer-backdrop" onclick={onClose}>
    <div
      class="tech-drawer"
      class:wide={activeTab !== 'overview'}
      role="dialog"
      aria-modal="true"
      aria-label="Capot technique"
      tabindex="-1"
      onclick={(e) => e.stopPropagation()}
    >
      <!-- Header -->
      <header class="drawer-head">
        <div>
          <div style="display:flex; align-items:center; gap:8px;">
            <h2>Capot technique</h2>
            {#if pendingApprovals.length > 0}
              <span class="badge warn">{pendingApprovals.length} EN ATTENTE</span>
            {/if}
          </div>
          <div class="drawer-sub mono">
            <span class="status-dot {wsStatus === 'connected' ? 'online' : ''}"></span>
            App Server Rust · WS {wsStatus} · {health ? `UEFN ${health.uefn_version} · ${health.mcp_mode}` : '127.0.0.1:4310'}
          </div>
        </div>
        <button class="btn btn-ghost btn-sm" onclick={onClose} aria-label="Fermer">Esc ✕</button>
      </header>

      <!-- Tabs -->
      <nav class="drawer-tabs">
        <button class="d-tab" class:active={activeTab === 'overview'} onclick={() => (activeTab = 'overview')}>
          Tout
        </button>
        <button class="d-tab" class:active={activeTab === 'outbox'} onclick={() => (activeTab = 'outbox')}>
          Outbox
        </button>
        <button class="d-tab" class:active={activeTab === 'proofs'} onclick={() => (activeTab = 'proofs')}>
          Validateurs &amp; Compat
        </button>
        <button class="d-tab" class:active={activeTab === 'agent'} onclick={() => (activeTab = 'agent')}>
          Console Agent
        </button>
        <button class="d-tab" class:active={activeTab === 'memory'} onclick={() => (activeTab = 'memory')}>
          Mémoire
        </button>
        <button class="d-tab" class:active={activeTab === 'pipeline'} onclick={() => (activeTab = 'pipeline')}>
          Portes &amp; Verrous
        </button>
        <button class="d-tab" class:active={activeTab === 'settings'} onclick={() => (activeTab = 'settings')}>
          Config TOML
        </button>
      </nav>

      <!-- Scrollable Body -->
      <div class="drawer-body">
        {#if activeTab === 'overview'}
          <!-- 1. Permission Approval Card -->
          {#if pendingApprovals.length > 0}
            {#each pendingApprovals as apr}
              <section class="tech-card approval-card">
                <div class="tech-card-head">
                  <strong>Approbation humaine requise</strong>
                  <span class="badge warn">ASK</span>
                </div>
                <p class="tech-desc">
                  L'agent <strong class="mono">{apr.role}</strong> demande <code class="mono">{apr.action}</code> sur <code class="mono">{apr.target}</code>.
                </p>
                <div class="tech-kv-box mono">
                  <div><span>Motif</span><strong>{apr.reason}</strong></div>
                  <div><span>Mode MCP</span><strong>{health?.mcp_mode || 'simulator'}</strong></div>
                </div>
                <div style="display:flex; gap:8px; margin-top:12px;">
                  <button class="btn btn-pass btn-sm" style="flex:1;" onclick={() => onResolveApproval(apr.approval_id, true)}>
                    ✓ Autoriser
                  </button>
                  <button class="btn btn-danger-outline btn-sm" style="flex:1;" onclick={() => onResolveApproval(apr.approval_id, false)}>
                    Refuser
                  </button>
                </div>
              </section>
            {/each}
          {:else}
            <section class="tech-card">
              <div class="tech-card-head">
                <strong>Permissions humaines</strong>
                <span class="badge pass">0 EN ATTENTE</span>
              </div>
              <p class="tech-desc" style="margin-bottom:0;">
                Aucune demande <code class="mono">ASK</code> en suspens. Les chemins protégés restent verrouillés en <code class="mono">DENY</code> dur.
              </p>
            </section>
          {/if}

          <!-- 2. Outbox Summary -->
          <section class="tech-card">
            <div class="tech-card-head">
              <strong class="section-label" style="color:var(--text-primary);">OUTBOX (DOSSIER D'ENVOI)</strong>
              <div style="display:flex; gap:6px;">
                <button class="btn btn-sm" onclick={dispatchPending} disabled={busyAction}>Envoyer pending</button>
                <button class="btn btn-ghost btn-sm" onclick={() => (activeTab = 'outbox')}>Ouvrir →</button>
              </div>
            </div>
            <div class="lot-list">
              {#each quickJobs.slice(0, 4) as job}
                <div class="lot-row">
                  <div>
                    <strong class="mono" style="font-size:12px;">{job.job_id}</strong>
                    <span class="mono" style="font-size:11px; color:var(--text-secondary);"> · {job.operations.length} ops</span>
                  </div>
                  <span class="badge {job.status === 'validated' ? 'pass' : job.status === 'pending' ? 'warn' : 'fail'}">
                    {job.status}
                  </span>
                </div>
              {:else}
                <p class="tech-desc" style="margin:0;">Aucun lot dans l'outbox.</p>
              {/each}
            </div>
          </section>

          <!-- 3. Protected Validators -->
          <section class="tech-card">
            <div class="tech-card-head">
              <strong class="section-label" style="color:var(--text-primary);">VALIDATEURS PROTÉGÉS</strong>
              <button class="btn btn-ghost btn-sm" onclick={runQuickValidators} disabled={busyAction}>Relancer</button>
            </div>
            <div class="val-rows">
              <div class="val-pill {quickVal?.manifest_integrity === 'OK' ? 'pass' : 'fail'}">
                <span class="mono">MANIFEST SHA-256</span>
                <strong class="mono">{quickVal?.manifest_integrity === 'OK' ? 'CONFORME' : quickVal?.manifest_integrity || '—'}</strong>
              </div>
              <div class="val-pill {quickVal?.latest_report?.golden_set_passed !== false ? 'pass' : 'fail'}">
                <span class="mono">Golden Set (anti-affaiblissement)</span>
                <strong class="mono">
                  {#if quickVal?.latest_report}
                    {quickVal.latest_report.golden_results?.filter((g) => g.passed).length || 0} / {quickVal.latest_report.golden_total} PASS
                  {:else}
                    20 / 20 PRÊT
                  {/if}
                </strong>
              </div>
            </div>
          </section>

          <!-- 4. Agent PC Compatibility -->
          <section class="tech-card">
            <div class="tech-card-head">
              <strong class="section-label" style="color:var(--text-primary);">COMPATIBILITÉ AGENT PC (UEFN)</strong>
              <button class="btn btn-ghost btn-sm" onclick={() => (activeTab = 'proofs')}>Matrice →</button>
            </div>
            {#if quickCompat}
              <div class="lot-list">
                {#each (quickCompat.rows || []).slice(0, 3) as row}
                  <div class="lot-row">
                    <span class="mono" style="font-size:11px;">{row.tool}</span>
                    <span class="badge {row.status === 'OK' ? 'pass' : row.status === 'UNTESTED' ? 'warn' : 'fail'}">
                      {row.status}
                    </span>
                  </div>
                {/each}
              </div>
            {:else}
              <p class="tech-desc" style="margin:0;">Ouvrez l'onglet Validateurs &amp; Compat pour ingérer une fixture PC.</p>
            {/if}
          </section>
        {:else if activeTab === 'outbox'}
          <OutboxView {activeProject} {notify} />
        {:else if activeTab === 'proofs'}
          <ProofsCompatView {activeProject} {notify} />
        {:else if activeTab === 'agent'}
          <AgentConsole
            appConfig={fullConfig?.app}
            {pendingApprovals}
            {onResolveApproval}
            {notify}
          />
        {:else if activeTab === 'memory'}
          <MemoryLibrary {pipelineData} {notify} />
        {:else if activeTab === 'pipeline'}
          <PipelineView {pipelineData} {onRefresh} {notify} />
        {:else if activeTab === 'settings'}
          <SettingsView {fullConfig} {onConfigSaved} {notify} />
        {/if}
      </div>

      <footer class="drawer-foot mono">
        <span>State : {health?.state_bytes ?? '—'} o / 20 480 o</span>
        <button class="btn btn-ghost btn-sm" onclick={() => (activeTab = 'agent')}>Console Agent →</button>
      </footer>
    </div>
  </div>
{/if}

<style>
  .drawer-backdrop {
    position: fixed;
    inset: 0;
    background: rgba(23, 25, 28, 0.36);
    backdrop-filter: blur(2px);
    z-index: 80;
    display: flex;
    justify-content: flex-end;
  }
  .tech-drawer {
    width: 100%;
    max-width: 540px;
    height: 100vh;
    background: var(--bg-surface);
    border-left: 1px solid var(--border-strong);
    box-shadow: -12px 0 40px rgba(0, 0, 0, 0.16);
    display: flex;
    flex-direction: column;
    transition: max-width 0.18s ease;
  }
  .tech-drawer.wide {
    max-width: 980px;
  }
  .drawer-head {
    padding: 14px 20px;
    border-bottom: 1px solid var(--border-subtle);
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 12px;
  }
  .drawer-head h2 {
    margin: 0;
    font-size: 16px;
    font-weight: 700;
  }
  .drawer-sub {
    margin-top: 3px;
    display: flex;
    align-items: center;
    gap: 7px;
    font-size: 11px;
    color: var(--text-secondary);
  }
  .drawer-tabs {
    padding: 10px 20px;
    border-bottom: 1px solid var(--border-subtle);
    display: flex;
    gap: 6px;
    overflow-x: auto;
    flex-shrink: 0;
    background: var(--bg-canvas);
  }
  .d-tab {
    border: 1px solid transparent;
    background: transparent;
    color: var(--text-secondary);
    font-size: 12px;
    font-weight: 600;
    padding: 5px 10px;
    border-radius: var(--radius-sm);
    cursor: pointer;
    white-space: nowrap;
  }
  .d-tab:hover {
    color: var(--text-primary);
  }
  .d-tab.active {
    background: var(--text-primary);
    color: var(--bg-surface);
  }
  .drawer-body {
    flex: 1;
    overflow-y: auto;
    padding: 18px 20px;
    display: flex;
    flex-direction: column;
    gap: 14px;
  }
  .tech-card {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 14px 16px;
  }
  .approval-card {
    border-color: var(--status-warn);
    background: var(--status-warn-bg);
  }
  .tech-card-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    margin-bottom: 10px;
  }
  .tech-desc {
    margin: 0 0 10px;
    font-size: 13px;
    color: var(--text-primary);
  }
  .tech-kv-box {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    padding: 8px 10px;
    font-size: 11px;
    display: flex;
    flex-direction: column;
    gap: 4px;
  }
  .tech-kv-box > div {
    display: flex;
    justify-content: space-between;
    gap: 8px;
  }
  .lot-list {
    display: flex;
    flex-direction: column;
    gap: 8px;
  }
  .lot-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    padding: 8px 10px;
    border-radius: var(--radius-sm);
    background: var(--bg-canvas);
    border: 1px solid var(--border-subtle);
  }
  .val-rows {
    display: flex;
    flex-direction: column;
    gap: 8px;
  }
  .val-pill {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 9px 12px;
    border-radius: var(--radius-sm);
    font-size: 12px;
  }
  .val-pill.pass {
    background: var(--status-pass-bg);
    color: var(--status-pass);
  }
  .val-pill.fail {
    background: var(--status-fail-bg);
    color: var(--status-fail);
  }
  .drawer-foot {
    padding: 10px 20px;
    border-top: 1px solid var(--border-subtle);
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 11px;
    color: var(--text-secondary);
    background: var(--bg-canvas);
  }
</style>
