<script>
  import { rpc } from '../lib/rpc.js';

  let { pipelineData, onRefresh, notify } = $props();

  let gateName = $state('gameplay');
  let gateCitation = $state('');
  let gateScope = $state('');
  let busy = $state(false);

  let newProjSlug = $state('');
  let newProjTitle = $state('');
  let slugEdited = $state(false);
  let newProjMode = $state('production');
  let showCreate = $state(false);

  let crTarget = $state('deliverables/brief.json');
  let crReason = $state('');
  let crCitation = $state('');

  const GATES_INFO = [
    { id: 'brief', label: 'Validation du Brief (Phase 1)' },
    { id: 'salle_grise', label: 'Test Salle grise 10 min (Phase 2A)' },
    { id: 'texte', label: 'Validation Texte & Plans (Phase 2A)' },
    { id: 'conception', label: 'Validation Images du monde (Phase 2B)' },
    { id: 'ecriture_uefn', label: "Autorisation d'écriture UEFN (Phase 3)" },
    { id: 'gameplay', label: 'Validation Gameplay Playtest (Phase 4)' },
    { id: 'planches', label: 'Validation Planches 2B+ (Phase 2B+)' },
    { id: 'verification', label: 'Validation 16 critères (Phase 6)' },
    { id: 'publication', label: 'Feu vert Publication (Phase 9)' }
  ];

  const STAGES = [
    { id: 'sur_papier', title: '1 · Sur papier' },
    { id: 'en_gris', title: '2 · En gris' },
    { id: 'en_vrai', title: '3 · En vrai' }
  ];

  let state = $derived(pipelineData?.state);
  let phases = $derived(pipelineData?.phases || []);

  function getGateLabel(gateId) {
    return GATES_INFO.find((g) => g.id === gateId)?.label || gateId;
  }

  function handleTitleInput(val) {
    newProjTitle = val;
    if (!slugEdited) {
      newProjSlug = val
        .toLowerCase()
        .normalize('NFD')
        .replace(/[\u0300-\u036f]/g, '')
        .replace(/[^a-z0-9]+/g, '-')
        .replace(/^-+|-+$/g, '');
    }
  }

  async function advanceTo(phaseId) {
    busy = true;
    try {
      await rpc('pipeline.advance', { target_phase: phaseId });
      notify(`Étape active : ${phaseId}`);
      await onRefresh();
    } catch (e) {
      notify(e.message, true);
    } finally {
      busy = false;
    }
  }

  async function submitGate(e) {
    e.preventDefault();
    if (gateCitation.trim().length < 3) {
      notify('Phrase de confirmation requise.', true);
      return;
    }
    busy = true;
    try {
      await rpc('pipeline.approve_gate', {
        gate: gateName,
        citation: gateCitation.trim(),
        scope: gateScope.trim() || null
      });
      gateCitation = '';
      gateScope = '';
      notify(`Validation « ${getGateLabel(gateName)} » enregistrée.`);
      await onRefresh();
    } catch (e) {
      notify(e.message, true);
    } finally {
      busy = false;
    }
  }

  async function toggleMode(mode) {
    busy = true;
    try {
      await rpc('pipeline.set_mode', { mode });
      notify(`Mode : ${mode === 'production' ? 'Production' : 'Prototype'}.`);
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
      slugEdited = false;
      notify('Nouveau projet créé.');
      await onRefresh();
    } catch (e) {
      notify(e.message, true);
    } finally {
      busy = false;
    }
  }

  async function submitChangeRequest(e) {
    e.preventDefault();
    busy = true;
    try {
      await rpc('pipeline.change_request', {
        target: crTarget,
        reason: crReason.trim(),
        citation: crCitation.trim() || null
      });
      crReason = '';
      crCitation = '';
      notify('Demande enregistrée.');
      await onRefresh();
    } catch (e) {
      notify(e.message, true);
    } finally {
      busy = false;
    }
  }
</script>

{#if state}
  <div class="pipeline-wrap">
    <div class="panel">
      <div class="panel-header" style="margin-bottom:10px;">
        <div>
          <strong class="panel-title">{state.title}</strong>
          <span class="helper-text" style="display:block;">Étape : <strong class="mono">{state.phase}</strong></span>
        </div>
        <div class="header-actions">
          <div class="pill-tabs" role="group" aria-label="Mode du projet">
            <button
              id="btn-mode-production"
              type="button"
              class="pill-tab"
              class:active={state.mode === 'production'}
              onclick={() => toggleMode('production')}
              disabled={busy}
            >
              Production
            </button>
            <button
              id="btn-mode-prototype"
              type="button"
              class="pill-tab"
              class:active={state.mode === 'prototype'}
              onclick={() => toggleMode('prototype')}
              disabled={busy}
            >
              Prototype
            </button>
          </div>
          <button id="btn-new-project" type="button" class="btn btn-sm" onclick={() => (showCreate = !showCreate)}>
            {showCreate ? 'Fermer' : '+ Projet'}
          </button>
        </div>
      </div>

      {#if showCreate}
        <form class="create-box" onsubmit={createProject}>
          <div class="grid-3">
            <div class="field">
              <label for="new-title">Nom de la map</label>
              <input
                id="new-title"
                class="input"
                value={newProjTitle}
                oninput={(e) => handleTitleInput(e.target.value)}
                placeholder="Ex : Cyber Market"
                required
              />
            </div>
            <div class="field">
              <label for="new-slug">Dossier</label>
              <input
                id="new-slug"
                class="input mono"
                value={newProjSlug}
                oninput={(e) => {
                  slugEdited = true;
                  newProjSlug = e.target.value;
                }}
                placeholder="cyber-market"
                required
              />
            </div>
            <div class="field">
              <label for="new-mode">Mode</label>
              <select id="new-mode" class="select" bind:value={newProjMode}>
                <option value="production">Production</option>
                <option value="prototype">Prototype</option>
              </select>
            </div>
          </div>
          <button id="btn-create-project-submit" type="submit" class="btn btn-primary btn-sm" disabled={busy}>
            Créer
          </button>
        </form>
      {/if}

      <details class="details-disclosure">
        <summary>Avancement manuel des phases ({phases.length})</summary>
        <div class="stages-grid" style="margin-top:10px;">
          {#each STAGES as stage}
            <div class="stage-col">
              <div class="stage-head"><strong>{stage.title}</strong></div>
              <div class="phase-list">
                {#each phases.filter((p) => p.stage === stage.id) as ph}
                  {@const isCurrent = state.phase === ph.id}
                  {@const curIdx = phases.findIndex((x) => x.id === state.phase)}
                  {@const phIdx = phases.findIndex((x) => x.id === ph.id)}
                  <div class="phase-card" class:current={isCurrent}>
                    <div class="phase-top">
                      <span class="phase-code mono">{ph.code}</span>
                      <span class="phase-name">{ph.label}</span>
                    </div>
                    {#if !isCurrent}
                      <button
                        id="btn-phase-{ph.id}"
                        type="button"
                        class="btn btn-sm"
                        style="margin-top:6px;"
                        onclick={() => advanceTo(ph.id)}
                        disabled={busy}
                      >
                        {phIdx < curIdx ? 'Revenir' : 'Activer →'}
                      </button>
                    {/if}
                  </div>
                {/each}
              </div>
            </div>
          {/each}
        </div>
      </details>
    </div>

    <div class="grid-2">
      <!-- Human Validations -->
      <div class="panel" style="margin-top:0;">
        <h3 class="panel-title" style="margin-bottom:10px;">Signer une porte</h3>
        <form onsubmit={submitGate}>
          <div class="field">
            <label for="gate-select">Porte</label>
            <select id="gate-select" class="select" bind:value={gateName}>
              {#each GATES_INFO as g}
                <option value={g.id}>{g.label} {state.gates[g.id] ? '✓' : ''}</option>
              {/each}
            </select>
          </div>
          <div class="field">
            <label for="gate-citation">Décision écrite</label>
            <input
              id="gate-citation"
              class="input"
              bind:value={gateCitation}
              placeholder="Ex : Playtest OK, validé pour la suite."
              required
            />
          </div>
          <div class="field">
            <label for="gate-scope">Zone (optionnel)</label>
            <input id="gate-scope" class="input" bind:value={gateScope} placeholder="Ex : Esplanade" />
          </div>
          <button id="btn-approve-gate" type="submit" class="btn btn-primary btn-sm" disabled={busy}>
            Signer la validation
          </button>
        </form>

        <details class="details-disclosure" style="margin-top:12px;">
          <summary>Validations signées ({Object.keys(state.gates).length})</summary>
          {#if Object.keys(state.gates).length > 0}
            <div class="table-wrap" style="margin-top:8px;">
              <table class="data-table">
                <thead>
                  <tr><th>Porte</th><th>Décision</th><th>Date</th></tr>
                </thead>
                <tbody>
                  {#each Object.entries(state.gates) as [k, rec]}
                    <tr>
                      <td><span class="badge pass">{getGateLabel(k)}</span></td>
                      <td>« {rec.citation} »</td>
                      <td class="mono" style="font-size:11px; white-space:nowrap;">{rec.ts_utc.slice(0, 16).replace('T', ' ')}</td>
                    </tr>
                  {/each}
                </tbody>
              </table>
            </div>
          {:else}
            <p class="helper-text" style="margin-top:8px;">Aucune validation signée.</p>
          {/if}
        </details>
      </div>

      <!-- Locked Deliverables & Change Requests -->
      <div class="panel" style="margin-top:0;">
        <h3 class="panel-title" style="margin-bottom:10px;">Demande de modification</h3>
        <form onsubmit={submitChangeRequest}>
          <div class="field">
            <label for="cr-target">Document ciblé</label>
            <input id="cr-target" class="input mono" bind:value={crTarget} required />
          </div>
          <div class="field">
            <label for="cr-reason">Motif</label>
            <input id="cr-reason" class="input" bind:value={crReason} placeholder="Ex : Élargir la rampe nord" required />
          </div>
          <div class="field">
            <label for="cr-citation">Accord de déverrouillage (optionnel)</label>
            <input id="cr-citation" class="input" bind:value={crCitation} placeholder="Ex : Déverrouiller pour mise à jour" />
          </div>
          <button id="btn-submit-cr" type="submit" class="btn btn-sm" disabled={busy}>
            Enregistrer la demande
          </button>
        </form>

        <details class="details-disclosure" style="margin-top:12px;">
          <summary>Documents verrouillés ({Object.keys(state.locks || {}).length})</summary>
          <div class="table-wrap" style="margin-top:8px;">
            <table class="data-table">
              <thead>
                <tr><th>Document</th><th>Empreinte</th><th>Motif</th></tr>
              </thead>
              <tbody>
                {#each Object.entries(state.locks || {}) as [path, lk]}
                  <tr>
                    <td class="mono" style="font-size:12px;">{path}</td>
                    <td class="mono" style="font-size:11px;">{lk.sha256.slice(0, 12)}</td>
                    <td>{lk.human_citation}</td>
                  </tr>
                {:else}
                  <tr><td colspan="3" style="color:var(--text-secondary);">Aucun document verrouillé.</td></tr>
                {/each}
              </tbody>
            </table>
          </div>
        </details>
      </div>
    </div>
  </div>
{:else}
  <div class="empty-card">
    <strong>Aucun projet actif</strong>
  </div>
{/if}

<style>
  .pipeline-wrap {
    display: flex;
    flex-direction: column;
    gap: 14px;
  }
  .header-actions {
    display: flex;
    gap: 8px;
    align-items: center;
    flex-wrap: wrap;
  }
  .create-box {
    background: var(--bg-elevated);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 14px;
    margin-bottom: 12px;
  }
  .stages-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 10px;
  }
  .stage-col {
    background: var(--bg-elevated);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    padding: 10px;
  }
  .stage-head {
    margin-bottom: 8px;
    font-family: var(--font-sans);
    font-size: 13px;
    color: var(--text-primary);
  }
  .phase-list {
    display: flex;
    flex-direction: column;
    gap: 8px;
  }
  .phase-card {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    padding: 8px 10px;
  }
  .phase-card.current {
    border-color: var(--accent);
  }
  .phase-top {
    display: flex;
    align-items: center;
    gap: 6px;
    flex-wrap: wrap;
  }
  .phase-code {
    font-size: 11px;
    font-weight: 700;
  }
  .phase-name {
    font-family: var(--font-sans);
    font-size: 13px;
    font-weight: 600;
    color: var(--text-primary);
  }
  @media (max-width: 980px) {
    .stages-grid {
      grid-template-columns: 1fr;
    }
  }
</style>
