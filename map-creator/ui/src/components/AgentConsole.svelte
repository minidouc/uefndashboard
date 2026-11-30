<script>
  import { onMount } from 'svelte';
  import { rpc } from '../lib/rpc.js';

  let { appConfig, pendingApprovals, onResolveApproval, notify } = $props();

  let selectedRole = $state('orchestrateur');
  let prompt = $state('');
  let running = $state(false);
  let sessions = $state([]);
  let activeSession = $state(null);

  const ROLE_SUMMARIES = {
    orchestrateur: "Coordonne l'avancement étape par étape et lance les vérifications.",
    directeur_creatif: "Clarifie la vision du jeu et cadre la direction artistique.",
    game_designer: "Définit la mécanique signature, les règles et le câblage UEFN.",
    level_designer: "Organise la map et conçoit les quartiers en 4 couches sur le plan 2D.",
    concepteur_images: "Rédige les prompts d'images en respectant les interdits visuels.",
    designer_interface: "Conçoit les menus, écrans et indicateurs HUD lisibles en partie.",
    narration: "Rédige les fiches personnages, dialogues et textes courts.",
    audio: "Définit les ambiances sonores, effets et musiques par zone.",
    programmeur_verse: "Écrit des modules Verse propres en réutilisant la bibliothèque.",
    critique: "Évalue les planches et captures selon la grille qualité."
  };

  const ROLE_FALLBACK_LABELS = {
    orchestrateur: 'Orchestrateur',
    directeur_creatif: 'Directeur créatif',
    game_designer: 'Game Designer',
    level_designer: 'Level Designer',
    concepteur_images: 'Concepteur images',
    designer_interface: 'Designer interface',
    narration: 'Narration',
    audio: 'Audio',
    programmeur_verse: 'Programmeur Verse',
    critique: 'Critique'
  };

  const STEP_KIND_META = {
    thought: { label: 'Analyse', cls: 'ai' },
    tool_call: { label: 'Action', cls: 'accent' },
    tool_result: { label: 'Résultat', cls: 'pass' },
    summary: { label: 'Synthèse', cls: 'accent' }
  };

  const TOOL_LABELS = {
    state_show: "État du projet",
    library_search: 'Recherche bibliothèque',
    plan_check: 'Vérification plan 2D',
    validator_run: 'Contrôle qualité',
    outbox_submit: 'Préparation envoi UEFN',
    outbox_status: 'Suivi envois UEFN',
    run_shell: 'Commande système',
    write_file: 'Écriture fichier',
    read_file: 'Lecture fichier',
    list_dir: 'Exploration dossier',
    mcp_call: 'Appel UEFN'
  };

  const QUICK_MISSIONS = [
    {
      label: 'Vérifier le plan',
      role: 'orchestrateur',
      prompt: "Vérifie l'état, cherche dans la bibliothèque et contrôle le plan district_plaza."
    },
    {
      label: 'Contrôle qualité',
      role: 'orchestrateur',
      prompt: 'Lance les validateurs protégés (golden + règles) sur le projet actif.'
    },
    {
      label: 'Préparer envoi UEFN',
      role: 'level_designer',
      prompt: "Prépare un nouveau lot dans l'outbox à partir du plan validé."
    }
  ];

  let rolesList = $derived(
    appConfig?.roles && Object.keys(appConfig.roles).length > 0
      ? Object.entries(appConfig.roles)
      : Object.entries(ROLE_FALLBACK_LABELS).map(([id, label]) => [id, { label }])
  );

  let currentRoleCfg = $derived(appConfig?.roles?.[selectedRole]);

  function getRoleLabel(id) {
    return appConfig?.roles?.[id]?.label || ROLE_FALLBACK_LABELS[id] || id;
  }

  function getRoleSummary(id, cfg) {
    if (ROLE_SUMMARIES[id]) return ROLE_SUMMARIES[id];
    if (cfg?.system_prompt) {
      const firstSentence = cfg.system_prompt.split('.')[0];
      return firstSentence ? `${firstSentence}.` : 'Spécialiste du studio.';
    }
    return 'Spécialiste du studio.';
  }

  function getStepMeta(step) {
    if (step.tool_exec) {
      return step.tool_exec.ok
        ? { label: 'Validé', cls: 'pass' }
        : { label: 'Bloqué', cls: 'fail' };
    }
    return STEP_KIND_META[step.kind] || { label: step.kind, cls: '' };
  }

  function getToolLabel(toolName) {
    return TOOL_LABELS[toolName] || toolName;
  }

  function getSessionStatusLabel(status) {
    if (status === 'completed') return 'Terminée';
    if (status === 'running') return 'En cours';
    if (status === 'failed') return 'Interrompue';
    return status;
  }

  async function loadHistory() {
    try {
      const res = await rpc('agent.history');
      sessions = res.sessions || [];
      if (!activeSession && sessions.length > 0) {
        activeSession = sessions[0];
      }
    } catch (e) {
      notify(e.message, true);
    }
  }

  async function runMission(e) {
    e?.preventDefault();
    if (!prompt.trim()) return;
    running = true;
    try {
      const session = await rpc('agent.run', { role: selectedRole, prompt: prompt.trim() });
      activeSession = session;
      sessions = [session, ...sessions.filter((s) => s.session_id !== session.session_id)];
      notify(`Mission de « ${getRoleLabel(selectedRole)} » terminée (${session.steps.length} étapes).`);
    } catch (err) {
      notify(err.message, true);
    } finally {
      running = false;
    }
  }

  function applyQuick(q) {
    selectedRole = q.role;
    prompt = q.prompt;
  }

  onMount(loadHistory);
</script>

<div class="assistant-wrap">
  <header class="assistant-head">
    <div class="assistant-title-row">
      <h1 class="assistant-title">Assistant IA</h1>
      <div class="role-pill-box">
        <label for="agent-role-select" class="role-pill-label">Spécialiste :</label>
        <select id="agent-role-select" class="role-pill-select" bind:value={selectedRole}>
          {#each rolesList as [id, r]}
            <option value={id}>{r.label}</option>
          {/each}
        </select>
      </div>
    </div>
    <p class="role-summary-line">{getRoleSummary(selectedRole, currentRoleCfg)}</p>
  </header>

  {#if pendingApprovals && pendingApprovals.length > 0}
    <div class="pending-box" role="region" aria-label="Autorisations humaines requises">
      <div class="pending-title">
        <strong>Autorisation requise ({pendingApprovals.length})</strong>
      </div>
      {#each pendingApprovals as apr}
        <div class="apr-card">
          <div class="apr-info">
            <div class="apr-title-row">
              <span class="badge warn">{apr.action}</span>
              <strong class="mono apr-target">{apr.target}</strong>
            </div>
            <p class="apr-reason">{apr.reason} · {getRoleLabel(apr.role)}</p>
          </div>
          <div class="apr-actions">
            <button type="button" class="btn btn-pass btn-sm" onclick={() => onResolveApproval(apr.approval_id, true)}>
              Autoriser
            </button>
            <button type="button" class="btn btn-danger-outline btn-sm" onclick={() => onResolveApproval(apr.approval_id, false)}>
              Refuser
            </button>
          </div>
        </div>
      {/each}
    </div>
  {/if}

  <form class="composer-card" onsubmit={runMission}>
    <textarea
      id="agent-prompt"
      class="textarea prompt-area"
      aria-label="Votre demande pour l'assistant IA"
      bind:value={prompt}
      placeholder="Décrivez votre demande (ex : vérifie le plan du quartier et lance les contrôles qualité)..."
    ></textarea>

    <div class="composer-foot">
      <div class="quick-bar" aria-label="Raccourcis de mission">
        {#each QUICK_MISSIONS as q}
          <button type="button" class="pill-tab quick-pill" onclick={() => applyQuick(q)}>
            {q.label}
          </button>
        {/each}
      </div>

      <button id="btn-agent-run" type="submit" class="btn btn-primary" disabled={running || !prompt.trim()}>
        {running ? 'En cours...' : 'Lancer →'}
      </button>
    </div>
  </form>

  {#if activeSession}
    <section class="result-card" aria-label="Résultat de la mission">
      <div class="result-head">
        <div class="result-meta">
          <strong>{getRoleLabel(activeSession.role)}</strong>
          <span class="badge {activeSession.status === 'completed' ? 'pass' : 'warn'}">
            {getSessionStatusLabel(activeSession.status)}
          </span>
        </div>
        {#if sessions.length > 1}
          <div class="history-pills" aria-label="Missions récentes">
            {#each sessions.slice(0, 4) as sess}
              <button
                type="button"
                class="pill-tab history-pill"
                class:active={activeSession?.session_id === sess.session_id}
                onclick={() => (activeSession = sess)}
                title={getRoleLabel(sess.role)}
              >
                <span class="mono">{sess.started_at.slice(11, 16)}</span>
              </button>
            {/each}
          </div>
        {/if}
      </div>

      <p class="summary-text">{activeSession.bounded_summary}</p>

      <details class="details-disclosure">
        <summary>Détails d'exécution ({activeSession.steps.length} étapes)</summary>
        <div class="steps-list">
          {#each activeSession.steps as st}
            {@const sMeta = getStepMeta(st)}
            <div class="step-item">
              <div class="step-top">
                <div class="step-badges">
                  <span class="badge {sMeta.cls}">Étape {st.step} · {sMeta.label}</span>
                  {#if st.tool_exec}
                    <span class="step-tool-label">{getToolLabel(st.tool_exec.tool)}</span>
                  {/if}
                </div>
                <span class="mono step-time">{st.ts_utc.slice(11, 19)}</span>
              </div>
              <p class="step-text">{st.text}</p>
              {#if st.tool_exec}
                <pre class="code-box" style="margin-top:8px; max-height:160px;">{JSON.stringify(st.tool_exec.ok ? st.tool_exec.output : st.tool_exec.error, null, 2)}</pre>
              {/if}
            </div>
          {/each}
        </div>
      </details>
    </section>
  {/if}
</div>

<style>
  .assistant-wrap {
    max-width: 780px;
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    gap: 18px;
    padding-top: 8px;
  }
  .assistant-head {
    display: flex;
    flex-direction: column;
    gap: 6px;
  }
  .assistant-title-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    flex-wrap: wrap;
  }
  .assistant-title {
    margin: 0;
    font-family: var(--font-sans);
    font-size: 24px;
    font-weight: 700;
    letter-spacing: -0.02em;
    color: var(--text-primary);
  }
  .role-pill-box {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: var(--bg-surface);
    border: 1px solid var(--border-strong);
    border-radius: var(--radius-pill);
    padding: 4px 12px 4px 14px;
  }
  .role-pill-label {
    font-family: var(--font-sans);
    font-size: 13px;
    color: var(--text-secondary);
    white-space: nowrap;
  }
  .role-pill-select {
    background: transparent;
    border: none;
    color: var(--accent);
    font-family: var(--font-sans);
    font-size: 13px;
    font-weight: 700;
    cursor: pointer;
    padding: 2px 4px;
  }
  .role-pill-select option {
    background: var(--bg-surface);
    color: var(--text-primary);
  }
  .role-pill-select:focus {
    outline: none;
  }
  .role-summary-line {
    margin: 0;
    font-family: var(--font-sans);
    font-size: 14px;
    line-height: 1.5;
    color: var(--text-secondary);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }
  .composer-card {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 16px;
    display: flex;
    flex-direction: column;
    gap: 12px;
  }
  .prompt-area {
    font-family: var(--font-sans);
    font-size: 15px;
    line-height: 1.55;
    min-height: 120px;
    background: var(--bg-canvas);
  }
  .composer-foot {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    flex-wrap: wrap;
  }
  .quick-bar {
    display: flex;
    gap: 6px;
    flex-wrap: wrap;
  }
  .quick-pill {
    font-size: 12px;
    padding: 5px 12px;
    background: var(--bg-elevated);
    border: 1px solid var(--border-subtle);
  }
  .pending-box {
    padding: 12px 14px;
    border-radius: var(--radius-md);
    background: var(--status-warn-bg);
    border: 1px solid var(--status-warn);
    display: flex;
    flex-direction: column;
    gap: 8px;
  }
  .pending-title {
    font-family: var(--font-sans);
    font-size: 13px;
    color: var(--text-primary);
  }
  .apr-card {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    padding: 10px 12px;
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    flex-wrap: wrap;
  }
  .apr-info {
    flex: 1;
    min-width: 200px;
  }
  .apr-title-row {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
  }
  .apr-target {
    font-size: 12px;
    color: var(--text-primary);
  }
  .apr-reason {
    margin: 4px 0 0;
    font-family: var(--font-sans);
    font-size: 13px;
    color: var(--text-secondary);
  }
  .apr-actions {
    display: flex;
    gap: 8px;
  }
  .result-card {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 18px 20px;
    display: flex;
    flex-direction: column;
    gap: 14px;
  }
  .result-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    flex-wrap: wrap;
  }
  .result-meta {
    display: flex;
    align-items: center;
    gap: 8px;
    font-family: var(--font-sans);
    font-size: 15px;
    color: var(--text-primary);
  }
  .history-pills {
    display: flex;
    gap: 6px;
    flex-wrap: wrap;
  }
  .history-pill {
    font-size: 11px;
    padding: 4px 10px;
  }
  .summary-text {
    margin: 0;
    font-family: var(--font-sans);
    white-space: pre-wrap;
    font-size: 14px;
    line-height: 1.6;
    color: var(--text-primary);
  }
  .steps-list {
    display: flex;
    flex-direction: column;
    gap: 8px;
    margin-top: 10px;
    max-height: 360px;
    overflow-y: auto;
  }
  .step-item {
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    padding: 10px 12px;
    background: var(--bg-elevated);
  }
  .step-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
  }
  .step-badges {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
  }
  .step-tool-label {
    font-family: var(--font-sans);
    font-size: 13px;
    font-weight: 600;
    color: var(--text-primary);
  }
  .step-time {
    font-size: 11px;
    color: var(--text-secondary);
  }
  .step-text {
    margin: 6px 0 0;
    font-family: var(--font-sans);
    font-size: 13px;
    line-height: 1.45;
    color: var(--text-secondary);
  }
</style>
