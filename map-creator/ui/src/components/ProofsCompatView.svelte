<script>
  import { onMount } from 'svelte';
  import { rpc } from '../lib/rpc.js';

  let { activeProject, notify } = $props();

  let valStatus = $state(null);
  let lastReport = $state(null);
  let events = $state([]);
  let provFilter = $state('all');
  let compat = $state(null);
  let circuitBreakers = $state({ writes_halted: false, blocked_tools: [], reason: '' });
  let runningVal = $state(false);

  // PC Agent fixture ingestion form
  let showIngest = $state(false);
  let ingTool = $state('EditorToolset.LevelToolset.AddToSceneFromAsset');
  let ingStatus = $state('OK');
  let ingUefn = $state('44.00');
  let ingNotes = $state('Testé sur UEFN 44.00 sur ce PC.');
  let ingPayload = $state('{\n  "returnValue": { "refPath": "/Game/Test/Main.Main:PersistentLevel.MC_Prop01" }\n}');
  let newBlockedTool = $state('');

  const PROVENANCE_LABELS = {
    validator: 'Vérifié par test',
    editor_readback: 'Relu dans UEFN',
    human: 'Validé par vous',
    script: 'Script local',
    agent_claim: 'Affirmation IA'
  };

  function getProvLabel(p) {
    return PROVENANCE_LABELS[p] || p;
  }

  function getCompatBadge(status) {
    if (status === 'OK') return { label: 'OK', cls: 'pass' };
    if (status === 'UNTESTED') return { label: 'À tester', cls: 'warn' };
    if (status === 'FORMAT_CHANGED') return { label: 'Modifié', cls: 'fail' };
    return { label: 'Erreur', cls: 'fail' };
  }

  async function loadAll() {
    try {
      const [vs, ev, cm, cfg] = await Promise.all([
        rpc('validators.status'),
        rpc('pipeline.events', { limit: 40, provenance: provFilter }),
        rpc('compat.status'),
        rpc('config.get')
      ]);
      valStatus = vs;
      lastReport = vs.latest_report;
      events = ev.events || [];
      compat = cm;
      circuitBreakers = cfg.circuit_breakers || { writes_halted: false, blocked_tools: [], reason: '' };
    } catch (e) {
      notify(e.message, true);
    }
  }

  async function runValidators(goldenOnly = false) {
    runningVal = true;
    try {
      const rep = await rpc('validators.run', { golden_only: goldenOnly });
      lastReport = rep;
      notify(
        `Qualité : ${rep.verdict} (${rep.golden_results.filter((g) => g.passed).length}/${rep.golden_total})`,
        rep.verdict !== 'PASS'
      );
      await loadAll();
    } catch (e) {
      notify(e.message, true);
    } finally {
      runningVal = false;
    }
  }

  async function toggleWritesHalted() {
    const next = {
      ...circuitBreakers,
      writes_halted: !circuitBreakers.writes_halted,
      reason: !circuitBreakers.writes_halted ? "Arrêt d'urgence activé depuis Système" : null
    };
    try {
      await rpc('config.update_circuit_breakers', next);
      circuitBreakers = next;
      notify(
        next.writes_halted
          ? "Arrêt d'urgence activé : écritures UEFN coupées."
          : 'Écritures UEFN rétablies.'
      );
    } catch (e) {
      notify(e.message, true);
    }
  }

  async function addBlockedTool() {
    if (!newBlockedTool.trim()) return;
    const next = {
      ...circuitBreakers,
      blocked_tools: [...new Set([...(circuitBreakers.blocked_tools || []), newBlockedTool.trim()])]
    };
    try {
      await rpc('config.update_circuit_breakers', next);
      circuitBreakers = next;
      newBlockedTool = '';
      notify('Commande ajoutée au blocage.');
    } catch (e) {
      notify(e.message, true);
    }
  }

  async function removeBlockedTool(tool) {
    const next = {
      ...circuitBreakers,
      blocked_tools: (circuitBreakers.blocked_tools || []).filter((t) => t !== tool)
    };
    try {
      await rpc('config.update_circuit_breakers', next);
      circuitBreakers = next;
    } catch (e) {
      notify(e.message, true);
    }
  }

  async function ingestFixture(e) {
    e.preventDefault();
    try {
      const parsed = JSON.parse(ingPayload);
      compat = await rpc('compat.ingest_fixture', {
        tool: ingTool.trim(),
        status: ingStatus,
        uefn_version: ingUefn.trim(),
        notes: ingNotes.trim(),
        payload: parsed
      });
      showIngest = false;
      notify(`Test PC enregistré pour ${ingTool} (${ingStatus}).`);
    } catch (err) {
      notify(`JSON invalide : ${err.message}`, true);
    }
  }

  onMount(loadAll);

  $effect(() => {
    if (activeProject) {
      loadAll();
    }
  });
</script>

<!-- 1. Quality Controls & 20/20 Anti-Error Battery -->
<div class="panel">
  <div class="panel-header">
    <div>
      <h2 class="panel-title">Contrôles Qualité</h2>
      <p class="helper-text">Intégrité des règles et batterie anti-erreur 20/20.</p>
    </div>
    <div class="header-actions">
      {#if valStatus}
        <span class="badge {valStatus.manifest_integrity === 'OK' ? 'pass' : 'fail'}">
          Règles : {valStatus.manifest_integrity === 'OK' ? 'OK' : valStatus.manifest_integrity}
        </span>
      {/if}
      <button id="btn-run-golden" type="button" class="btn btn-sm" onclick={() => runValidators(true)} disabled={runningVal}>
        20 cas pièges
      </button>
      <button id="btn-run-validators" type="button" class="btn btn-primary btn-sm" onclick={() => runValidators(false)} disabled={runningVal}>
        {runningVal ? 'Contrôle...' : 'Contrôle complet'}
      </button>
    </div>
  </div>

  {#if lastReport}
    <div class="grid-3" style="margin-bottom:12px;">
      <div class="kpi">
        <span class="section-label">Verdict</span>
        <strong class={lastReport.verdict === 'PASS' ? 'txt-pass' : 'txt-fail'}>
          {lastReport.verdict === 'PASS' ? 'CONFORME' : lastReport.verdict}
        </strong>
      </div>
      <div class="kpi">
        <span class="section-label">Anti-erreur</span>
        <strong class="mono {lastReport.golden_set_passed ? 'txt-pass' : 'txt-fail'}">
          {lastReport.golden_results?.filter((g) => g.passed).length || 0} / {lastReport.golden_total}
        </strong>
      </div>
      <div class="kpi">
        <span class="section-label">Règles projet</span>
        <strong class="mono">{lastReport.rules?.length || 0}</strong>
      </div>
    </div>

    {#if lastReport.rules && lastReport.rules.length > 0}
      <details class="details-disclosure" style="margin-bottom:10px;">
        <summary>Détail des règles ({lastReport.rules.length})</summary>
        <div class="table-wrap" style="margin-top:10px;">
          <table class="data-table">
            <thead>
              <tr><th>Règle</th><th>Verdict</th><th>Testés</th><th>Détails</th></tr>
            </thead>
            <tbody>
              {#each lastReport.rules as r}
                <tr>
                  <td class="mono">{r.rule}</td>
                  <td><span class="badge {r.verdict === 'PASS' ? 'pass' : 'fail'}">{r.verdict}</span></td>
                  <td class="mono">{r.checked_count}</td>
                  <td>
                    {#if r.violations.length === 0}
                      <span class="txt-pass" style="font-size:12px;">OK</span>
                    {:else}
                      {#each r.violations as v}
                        <div class="txt-fail" style="font-size:12px;">{v.detail}</div>
                      {/each}
                    {/if}
                  </td>
                </tr>
              {/each}
            </tbody>
          </table>
        </div>
      </details>
    {/if}

    {#if lastReport.golden_results && lastReport.golden_results.length > 0}
      <details class="details-disclosure">
        <summary>Tests anti-erreur ({lastReport.golden_results.length})</summary>
        <div class="golden-grid" style="margin-top:10px;">
          {#each lastReport.golden_results as g}
            <div class="golden-chip" class:fail={!g.passed}>
              <span class="mono" style="font-size:11px;">{g.case_id}</span>
              <span class="badge {g.passed ? 'pass' : 'fail'}">{g.passed ? 'OK' : 'ÉCHEC'}</span>
            </div>
          {/each}
        </div>
      </details>
    {/if}
  {:else}
    <div class="empty-card">
      <strong>Aucun contrôle lancé</strong>
    </div>
  {/if}
</div>

<!-- 2. Emergency Write Stop -->
<div class="panel emergency-panel" class:halted={circuitBreakers.writes_halted}>
  <div class="panel-header" style="margin-bottom:10px;">
    <div class="emergency-title-row">
      <h3 class="panel-title">Arrêt d'urgence des écritures UEFN</h3>
      <span class="badge {circuitBreakers.writes_halted ? 'fail' : 'pass'}">
        {circuitBreakers.writes_halted ? 'COUPÉ' : 'ACTIF'}
      </span>
    </div>
    <button
      id="btn-toggle-killswitch"
      type="button"
      class="btn btn-sm {circuitBreakers.writes_halted ? 'btn-pass' : 'btn-danger'}"
      onclick={toggleWritesHalted}
    >
      {circuitBreakers.writes_halted ? 'Rétablir' : "Arrêt d'urgence"}
    </button>
  </div>

  <details class="details-disclosure">
    <summary>Blocage par commande ({(circuitBreakers.blocked_tools || []).length})</summary>
    <div style="margin-top:10px;">
      <div class="block-tool-row">
        <input
          class="input mono"
          bind:value={newBlockedTool}
          placeholder="Ex : EditorToolset.LevelToolset.SetActorFolder"
          aria-label="Commande à bloquer"
        />
        <button type="button" class="btn btn-sm" onclick={addBlockedTool}>Bloquer</button>
      </div>
      <div class="blocked-list">
        {#each circuitBreakers.blocked_tools || [] as bt}
          <span class="badge fail">
            {bt}
            <button
              type="button"
              class="remove-chip-btn"
              aria-label="Débloquer {bt}"
              onclick={() => removeBlockedTool(bt)}
            >
              ×
            </button>
          </span>
        {:else}
          <span class="helper-text">Aucune commande bloquée.</span>
        {/each}
      </div>
    </div>
  </details>
</div>

<!-- 3. Secondary Disclosures: PC Compatibility & Proof Journal -->
<details class="details-disclosure">
  <summary>
    Compatibilité UEFN sur ce PC
    {#if compat}
      · {compat.counts.ok} OK, {compat.counts.untested} à tester
    {/if}
  </summary>
  <div class="disclosure-body">
    <div class="disclosure-head">
      <span class="helper-text">
        {#if compat}UEFN {compat.uefn_version_target}{/if}
      </span>
      <button id="btn-ingest-fixture" type="button" class="btn btn-sm" onclick={() => (showIngest = !showIngest)}>
        {showIngest ? 'Fermer' : '+ Test PC'}
      </button>
    </div>

    {#if showIngest}
      <form class="sub-box" onsubmit={ingestFixture}>
        <div class="grid-3">
          <div class="field">
            <label for="ing-tool">Commande UEFN</label>
            <input id="ing-tool" class="input mono" bind:value={ingTool} required />
          </div>
          <div class="field">
            <label for="ing-st">Résultat</label>
            <select id="ing-st" class="select" bind:value={ingStatus}>
              <option value="OK">OK</option>
              <option value="FORMAT_CHANGED">Modifié</option>
              <option value="BROKEN">Erreur</option>
              <option value="UNTESTED">À tester</option>
            </select>
          </div>
          <div class="field">
            <label for="ing-v">Version UEFN</label>
            <input id="ing-v" class="input mono" bind:value={ingUefn} />
          </div>
        </div>
        <div class="field">
          <label for="ing-notes">Observation</label>
          <input id="ing-notes" class="input" bind:value={ingNotes} />
        </div>
        <div class="field">
          <label for="ing-json">JSON capturé</label>
          <textarea id="ing-json" class="textarea mono" bind:value={ingPayload}></textarea>
        </div>
        <button type="submit" class="btn btn-primary btn-sm">Enregistrer</button>
      </form>
    {/if}

    {#if compat && compat.rows?.length > 0}
      <div class="table-wrap">
        <table class="data-table">
          <thead><tr><th>Commande</th><th>État</th><th>Observation</th></tr></thead>
          <tbody>
            {#each compat.rows as row}
              {@const cMeta = getCompatBadge(row.status)}
              <tr>
                <td class="mono" style="font-size:12px;">{row.tool}</td>
                <td><span class="badge {cMeta.cls}">{cMeta.label}</span></td>
                <td style="font-size:13px; color:var(--text-secondary);">{row.notes}</td>
              </tr>
            {/each}
          </tbody>
        </table>
      </div>
    {/if}
  </div>
</details>

<details class="details-disclosure">
  <summary>Historique des preuves ({events.length})</summary>
  <div class="disclosure-body">
    <div class="disclosure-head">
      <span class="helper-text">Journal vérifié par tests et actions humaines</span>
      <select class="select prov-select" bind:value={provFilter} onchange={loadAll} aria-label="Filtrer par provenance">
        <option value="all">Toutes sources</option>
        <option value="validator">Test</option>
        <option value="editor_readback">UEFN</option>
        <option value="human">Humain</option>
        <option value="script">Script</option>
        <option value="agent_claim">IA</option>
      </select>
    </div>
    <div class="events-scroll">
      {#each events as ev}
        <div class="evt-row">
          <span class="badge {ev.provenance === 'agent_claim' ? 'warn' : ev.provenance === 'script' ? '' : 'pass'}">
            {getProvLabel(ev.provenance)}
          </span>
          <div style="flex:1;">
            <div class="evt-msg">{ev.message}</div>
            {#if ev.proof}
              <div class="mono evt-proof">{ev.proof}</div>
            {/if}
          </div>
          <span class="mono evt-time">{ev.ts_utc.slice(11, 19)}</span>
        </div>
      {:else}
        <p class="helper-text">Aucun événement.</p>
      {/each}
    </div>
  </div>
</details>

<style>
  .header-actions {
    display: flex;
    gap: 8px;
    align-items: center;
    flex-wrap: wrap;
  }
  .kpi {
    background: var(--bg-elevated);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 12px 14px;
    display: flex;
    flex-direction: column;
    gap: 4px;
  }
  .kpi strong {
    font-size: 17px;
  }
  .txt-pass { color: var(--status-pass); }
  .txt-fail { color: var(--status-fail); }
  .golden-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
    gap: 8px;
  }
  .golden-chip {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 8px 10px;
    border-radius: var(--radius-sm);
    border: 1px solid var(--border-subtle);
    background: var(--bg-elevated);
  }
  .golden-chip.fail {
    border-color: var(--status-fail);
  }
  .sub-box {
    background: var(--bg-elevated);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 14px;
    margin-bottom: 12px;
  }
  .emergency-panel.halted {
    border-color: var(--status-fail);
  }
  .emergency-title-row {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
  }
  .block-tool-row {
    display: flex;
    gap: 8px;
    margin-bottom: 10px;
  }
  .blocked-list {
    display: flex;
    gap: 6px;
    flex-wrap: wrap;
  }
  .remove-chip-btn {
    border: none;
    background: transparent;
    color: inherit;
    cursor: pointer;
    padding: 0 3px;
    font-weight: 700;
  }
  .disclosure-body {
    margin-top: 10px;
    display: flex;
    flex-direction: column;
    gap: 10px;
  }
  .disclosure-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    flex-wrap: wrap;
  }
  .prov-select {
    width: auto;
    font-family: var(--font-sans);
    font-size: 13px;
    border-radius: 9999px;
    padding: 6px 12px;
  }
  .events-scroll {
    max-height: 280px;
    overflow-y: auto;
    display: flex;
    flex-direction: column;
    gap: 8px;
  }
  .evt-row {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    padding-bottom: 8px;
    border-bottom: 1px solid var(--border-subtle);
  }
  .evt-msg {
    font-family: var(--font-sans);
    font-size: 13px;
    line-height: 1.45;
    color: var(--text-primary);
  }
  .evt-proof {
    font-size: 11px;
    color: var(--text-secondary);
    margin-top: 2px;
  }
  .evt-time {
    font-size: 11px;
    color: var(--text-secondary);
    white-space: nowrap;
  }
</style>
