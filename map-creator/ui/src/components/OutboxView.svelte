<script>
  import { onMount } from 'svelte';
  import { rpc } from '../lib/rpc.js';

  let { activeProject, notify } = $props();

  let jobs = $state([]);
  let dispatchMode = $state('simulator');
  let busyJob = $state(null);
  let inspectedRaw = $state(null);
  let inspectedPath = $state('');

  const COLUMNS = [
    { id: 'pending', label: 'En attente', badge: 'warn' },
    { id: 'sent', label: 'Envoyé', badge: 'accent' },
    { id: 'validated', label: 'Confirmé', badge: 'pass' },
    { id: 'failed', label: 'À corriger', badge: 'fail' }
  ];

  async function loadJobs() {
    try {
      const res = await rpc('outbox.list');
      jobs = res.jobs || [];
    } catch (e) {
      notify(e.message, true);
    }
  }

  async function dispatchJob(jobId) {
    busyJob = jobId;
    try {
      const rep = await rpc('outbox.dispatch', { job_id: jobId, mode: dispatchMode });
      notify(
        `Lot '${jobId}' → ${rep.job.status} (${rep.readback_actor_count} objets relus, sauvegarde=${rep.save_verified ? 'OK' : 'non'}).`,
        rep.job.status !== 'validated'
      );
      await loadJobs();
    } catch (e) {
      notify(e.message, true);
    } finally {
      busyJob = null;
    }
  }

  async function viewRaw(path) {
    try {
      inspectedPath = path;
      inspectedRaw = await rpc('outbox.get_raw_response', { path });
    } catch (e) {
      notify(e.message, true);
    }
  }

  onMount(loadJobs);

  $effect(() => {
    if (activeProject) {
      loadJobs();
    }
  });
</script>

<div class="panel">
  <div class="panel-header">
    <div>
      <h2 class="panel-title">Envoi vers UEFN</h2>
      <p class="helper-text">Lots prêts à être envoyés, sauvegardés et relus.</p>
    </div>
    <div class="outbox-controls">
      <select id="outbox-mode-select" class="select mode-select" bind:value={dispatchMode} aria-label="Mode d'envoi vers UEFN">
        <option value="simulator">Simulateur</option>
        <option value="live">UEFN Live (127.0.0.1:8000)</option>
      </select>
      <button id="btn-outbox-refresh" type="button" class="btn btn-sm" onclick={loadJobs}>
        Actualiser
      </button>
    </div>
  </div>

  <div class="grid-4">
    {#each COLUMNS as col}
      {@const colJobs = jobs.filter((j) => j.status === col.id)}
      <div class="outbox-col">
        <div class="outbox-col-head">
          <span class="col-title">{col.label}</span>
          <span class="badge {col.badge}">{colJobs.length}</span>
        </div>

        {#each colJobs as job}
          <div class="job-card">
            <div class="job-top">
              <strong class="mono job-id">{job.job_id}</strong>
              <span class="badge mono">{job.lot_id}</span>
            </div>
            <div class="job-meta">
              <span>{job.district_id} · <span class="mono">{job.operations.length}</span> ops</span>
            </div>
            {#if job.error_excerpt}
              <div class="error-excerpt">{job.error_excerpt}</div>
            {/if}
            <div class="job-actions">
              {#if job.status === 'pending' || job.status === 'failed'}
                <button
                  id="btn-dispatch-{job.job_id}"
                  type="button"
                  class="btn btn-primary btn-sm"
                  onclick={() => dispatchJob(job.job_id)}
                  disabled={busyJob === job.job_id}
                >
                  {busyJob === job.job_id ? 'Envoi...' : 'Envoyer →'}
                </button>
              {/if}
              {#if job.raw_response_path}
                <button
                  id="btn-raw-{job.job_id}"
                  type="button"
                  class="btn btn-ghost btn-sm"
                  onclick={() => viewRaw(job.raw_response_path)}
                >
                  Preuve JSON
                </button>
              {/if}
            </div>
            {#if (job.layers_included && job.layers_included.length > 0) || job.attempts > 0}
              <details class="details-disclosure" style="margin-top:8px;">
                <summary>Détails</summary>
                <div class="job-extra">
                  <span class="mono">Essais {job.attempts}/{job.max_attempts}</span>
                  {#if job.layers_included && job.layers_included.length > 0}
                    <div class="job-layers">
                      {#each job.layers_included as l}
                        <span class="badge layer-badge">{l}</span>
                      {/each}
                    </div>
                  {/if}
                </div>
              </details>
            {/if}
          </div>
        {:else}
          <div class="empty-col">Aucun lot</div>
        {/each}
      </div>
    {/each}
  </div>
</div>

{#if inspectedRaw}
  <details class="details-disclosure" open>
    <summary>Preuve JSON ({inspectedPath})</summary>
    <div style="margin-top:8px;">
      <div style="display:flex; justify-content:flex-end; margin-bottom:6px;">
        <button type="button" class="btn btn-ghost btn-sm" onclick={() => (inspectedRaw = null)}>Fermer</button>
      </div>
      <pre class="code-box">{JSON.stringify(inspectedRaw, null, 2)}</pre>
    </div>
  </details>
{/if}

<style>
  .outbox-controls {
    display: flex;
    gap: 8px;
    align-items: center;
    flex-wrap: wrap;
  }
  .mode-select {
    width: auto;
    font-family: var(--font-sans);
    font-size: 13px;
    border-radius: 9999px;
    padding: 6px 14px;
  }
  .outbox-col {
    background: var(--bg-elevated);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 12px;
    min-height: 180px;
  }
  .outbox-col-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    padding-bottom: 8px;
    margin-bottom: 10px;
    border-bottom: 1px solid var(--border-subtle);
  }
  .col-title {
    font-family: var(--font-sans);
    font-size: 13px;
    font-weight: 700;
    color: var(--text-primary);
  }
  .job-card {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    padding: 10px 12px;
    margin-bottom: 8px;
  }
  .job-top {
    display: flex;
    justify-content: space-between;
    gap: 6px;
    align-items: center;
  }
  .job-id {
    font-size: 12px;
    color: var(--text-primary);
    overflow: hidden;
    text-overflow: ellipsis;
  }
  .job-meta {
    font-family: var(--font-sans);
    font-size: 12px;
    color: var(--text-secondary);
    margin: 4px 0;
  }
  .job-extra {
    margin-top: 6px;
    display: flex;
    flex-direction: column;
    gap: 6px;
    font-size: 11px;
    color: var(--text-secondary);
  }
  .job-layers {
    display: flex;
    gap: 4px;
    flex-wrap: wrap;
  }
  .layer-badge {
    font-size: 10px;
  }
  .error-excerpt {
    margin-top: 6px;
    padding: 6px 8px;
    border-radius: var(--radius-sm);
    background: var(--status-fail-bg);
    color: var(--status-fail);
    font-family: var(--font-sans);
    font-size: 12px;
  }
  .job-actions {
    display: flex;
    gap: 6px;
    margin-top: 8px;
    flex-wrap: wrap;
  }
  .empty-col {
    text-align: center;
    color: var(--text-secondary);
    font-family: var(--font-sans);
    font-size: 12px;
    padding: 20px 8px;
    border: 1px dashed var(--border-subtle);
    border-radius: var(--radius-sm);
  }
</style>
