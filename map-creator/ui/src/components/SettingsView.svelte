<script>
  import { rpc } from '../lib/rpc.js';
  import { THEME_PRESETS, applyThemeFromConfig } from '../lib/theme.js';

  let { fullConfig, onConfigSaved, notify } = $props();

  let subtab = $state('theme');
  let appDraft = $state(null);
  let mcpDraft = $state(null);
  let permDraft = $state(null);
  let saving = $state(false);
  let pingResult = $state({});

  let newMcpId = $state('');
  let newMcpLabel = $state('');
  let newMcpEndpoint = $state('http://127.0.0.1:8030/mcp');

  const SHORTCUT_LABELS = {
    nav_pipeline: 'Studio',
    nav_plan: 'Plan 2D',
    nav_outbox: 'Envoi UEFN',
    nav_memory: 'Bibliothèque',
    nav_proofs: 'Qualité',
    nav_agent: 'Assistant IA',
    nav_settings: 'Réglages',
    run_validators: 'Contrôles qualité',
    dispatch_outbox: 'Envoyer lot',
    toggle_theme: 'Thème'
  };

  const DECISION_LABELS = {
    allow: 'Autorisé',
    ask: 'Demander',
    deny: 'Bloqué'
  };

  const ALL_TOOLS = [
    'read_file', 'write_file', 'list_dir', 'run_shell', 'state_show',
    'state_event', 'outbox_submit', 'outbox_status', 'plan_check',
    'library_search', 'validator_run', 'mcp_call'
  ];

  let orderedThemePresets = $derived.by(() => {
    const entries = Object.entries(THEME_PRESETS);
    const first = entries.filter(([id]) => id === 'synapse-obsidian');
    const rest = entries.filter(([id]) => id !== 'synapse-obsidian');
    return [...first, ...rest];
  });

  $effect(() => {
    if (fullConfig && !appDraft) {
      appDraft = structuredClone(fullConfig.app);
      mcpDraft = structuredClone(fullConfig.mcp);
      permDraft = structuredClone(fullConfig.permissions);
    }
  });

  function applyPreset(presetId) {
    const preset = THEME_PRESETS[presetId];
    if (!preset || !appDraft) return;
    appDraft.theme.preset = presetId;
    appDraft.theme.vars = { ...preset.vars };
    applyThemeFromConfig(appDraft.theme);
  }

  function updateCssVar(key, val) {
    appDraft.theme.vars[key] = val;
    applyThemeFromConfig(appDraft.theme);
  }

  function toggleTool(toolName) {
    const set = new Set(appDraft.tools.enabled);
    if (set.has(toolName)) set.delete(toolName);
    else set.add(toolName);
    appDraft.tools.enabled = [...set];
  }

  async function saveApp() {
    saving = true;
    try {
      await rpc('config.update_app', appDraft);
      applyThemeFromConfig(appDraft.theme);
      notify('Réglages enregistrés.');
      await onConfigSaved();
    } catch (e) {
      notify(e.message, true);
    } finally {
      saving = false;
    }
  }

  async function saveMcp() {
    saving = true;
    try {
      await rpc('config.update_mcp', mcpDraft);
      notify('Serveurs MCP enregistrés.');
      await onConfigSaved();
    } catch (e) {
      notify(e.message, true);
    } finally {
      saving = false;
    }
  }

  async function pingServer(name) {
    try {
      const r = await rpc('mcp.ping', { server: name });
      pingResult = { ...pingResult, [name]: r };
    } catch (e) {
      notify(e.message, true);
    }
  }

  function addMcpExtension(e) {
    e.preventDefault();
    const id = newMcpId.trim().toLowerCase().replace(/[^a-z0-9_]/g, '_');
    if (!id) return;
    mcpDraft.servers[id] = {
      label: newMcpLabel.trim() || id,
      enabled: true,
      transport: 'http',
      endpoint: newMcpEndpoint.trim(),
      timeout_secs: 60,
      cooldown_secs: 0,
      max_retries: 3,
      mode: 'simulator',
      command: null,
      args: [],
      allowed_read_tools: [],
      allowed_write_tools: [],
      forbidden_tools: []
    };
    newMcpId = '';
    newMcpLabel = '';
  }
</script>

{#if appDraft}
  <div class="panel">
    <div class="panel-header">
      <h2 class="panel-title">Réglages</h2>
      <div class="pill-tabs" role="tablist" aria-label="Catégories de réglages">
        <button
          type="button"
          role="tab"
          aria-selected={subtab === 'theme'}
          class="pill-tab"
          class:active={subtab === 'theme'}
          onclick={() => (subtab = 'theme')}
        >
          Thème
        </button>
        <button
          type="button"
          role="tab"
          aria-selected={subtab === 'roles'}
          class="pill-tab"
          class:active={subtab === 'roles'}
          onclick={() => (subtab = 'roles')}
        >
          Spécialistes IA
        </button>
        <button
          type="button"
          role="tab"
          aria-selected={subtab === 'mcp'}
          class="pill-tab"
          class:active={subtab === 'mcp'}
          onclick={() => (subtab = 'mcp')}
        >
          Serveurs MCP
        </button>
        <button
          type="button"
          role="tab"
          aria-selected={subtab === 'perms'}
          class="pill-tab"
          class:active={subtab === 'perms'}
          onclick={() => (subtab = 'perms')}
        >
          Sécurité
        </button>
      </div>
    </div>

    {#if subtab === 'theme'}
      <div class="sub-box">
        <h3 class="sub-title" style="margin-bottom:10px;">Thème visuel</h3>
        <div class="preset-pills">
          {#each orderedThemePresets as [pid, preset]}
            <button
              id="btn-preset-{pid}"
              type="button"
              class="pill-tab preset-pill"
              class:active={appDraft.theme.preset === pid}
              onclick={() => applyPreset(pid)}
            >
              {preset.label}
            </button>
          {/each}
        </div>
      </div>

      <details class="details-disclosure" style="margin-bottom:12px;">
        <summary>Couleurs personnalisées</summary>
        <div class="color-grid" style="margin-top:10px;">
          {#each ['bg_canvas', 'bg_surface', 'bg_sidebar', 'accent', 'status_pass', 'layer_a', 'layer_c', 'layer_d'] as k}
            <label class="color-item">
              <input
                type="color"
                value={appDraft.theme.vars[k] || '#00FFC2'}
                oninput={(e) => updateCssVar(k, e.target.value)}
              />
              <span class="mono" style="font-size:12px;">--{k.replace(/_/g, '-')}</span>
            </label>
          {/each}
        </div>
      </details>

      <details class="details-disclosure" style="margin-bottom:14px;">
        <summary>Raccourcis clavier</summary>
        <div class="grid-2" style="margin-top:10px;">
          {#each Object.keys(appDraft.shortcuts) as sk}
            <div class="field">
              <label for="sc-{sk}">{SHORTCUT_LABELS[sk] || sk}</label>
              <input id="sc-{sk}" class="input mono pill-input" bind:value={appDraft.shortcuts[sk]} />
            </div>
          {/each}
        </div>
      </details>

      <button id="btn-save-app-toml" type="button" class="btn btn-primary btn-sm" onclick={saveApp} disabled={saving}>
        {saving ? 'Enregistrement...' : 'Enregistrer'}
      </button>
    {:else if subtab === 'roles'}
      <details class="details-disclosure" style="margin-bottom:14px;">
        <summary>Outils autorisés ({appDraft.tools.enabled.length} / {ALL_TOOLS.length})</summary>
        <div class="tools-wrap" style="margin-top:10px;">
          {#each ALL_TOOLS as t}
            <label class="tool-toggle">
              <input type="checkbox" checked={appDraft.tools.enabled.includes(t)} onchange={() => toggleTool(t)} />
              <span class="mono">{t}</span>
            </label>
          {/each}
        </div>
      </details>

      <div class="roles-grid">
        {#each Object.entries(appDraft.roles) as [rid, role]}
          <div class="role-card">
            <div class="role-card-head">
              <strong>{role.label}</strong>
              <span class="badge mono">{role.tier}</span>
            </div>
            <div class="grid-2">
              <div class="field">
                <label for="rp-{rid}">Fournisseur</label>
                <select id="rp-{rid}" class="select pill-input" bind:value={appDraft.roles[rid].provider}>
                  {#each Object.keys(appDraft.providers) as pk}
                    <option value={pk}>{pk}</option>
                  {/each}
                </select>
              </div>
              <div class="field">
                <label for="rm-{rid}">Modèle</label>
                <input id="rm-{rid}" class="input mono pill-input" bind:value={appDraft.roles[rid].model} />
              </div>
            </div>
            <details class="details-disclosure">
              <summary>Consigne système</summary>
              <textarea
                id="rs-{rid}"
                aria-label="Consigne système de {role.label}"
                class="textarea"
                style="margin-top:8px;"
                bind:value={appDraft.roles[rid].system_prompt}
              ></textarea>
            </details>
          </div>
        {/each}
      </div>
      <div style="margin-top:14px;">
        <button type="button" class="btn btn-primary btn-sm" onclick={saveApp} disabled={saving}>
          {saving ? 'Enregistrement...' : 'Enregistrer'}
        </button>
      </div>
    {:else if subtab === 'mcp' && mcpDraft}
      <div class="table-wrap" style="margin-bottom:14px;">
        <table class="data-table">
          <thead>
            <tr><th>Serveur</th><th>Mode</th><th>Actif</th><th>Test</th></tr>
          </thead>
          <tbody>
            {#each Object.entries(mcpDraft.servers) as [sid, srv]}
              <tr>
                <td>
                  <strong>{srv.label}</strong>
                  <div class="mono" style="font-size:11px; color:var(--text-secondary);">{srv.endpoint}</div>
                </td>
                <td>
                  <select class="select pill-input" bind:value={mcpDraft.servers[sid].mode} aria-label="Mode de {srv.label}">
                    <option value="simulator">Simulateur</option>
                    <option value="live">UEFN Live</option>
                  </select>
                </td>
                <td>
                  <label class="switch-label">
                    <input type="checkbox" bind:checked={mcpDraft.servers[sid].enabled} />
                    <span>{srv.enabled ? 'Oui' : 'Non'}</span>
                  </label>
                </td>
                <td>
                  <button type="button" class="btn btn-sm" onclick={() => pingServer(sid)}>Ping</button>
                  {#if pingResult[sid]}
                    <span class="badge {pingResult[sid].online ? 'pass' : 'fail'}" style="margin-left:6px;">
                      {pingResult[sid].online ? 'OK' : 'HS'}
                    </span>
                  {/if}
                </td>
              </tr>
            {/each}
          </tbody>
        </table>
      </div>

      <details class="details-disclosure" style="margin-bottom:14px;">
        <summary>+ Ajouter un serveur MCP</summary>
        <form class="sub-box" style="margin-top:10px;" onsubmit={addMcpExtension}>
          <div class="grid-3">
            <div class="field">
              <label for="nm-id">Identifiant</label>
              <input id="nm-id" class="input mono pill-input" bind:value={newMcpId} placeholder="blender_mcp" required />
            </div>
            <div class="field">
              <label for="nm-lbl">Nom</label>
              <input id="nm-lbl" class="input pill-input" bind:value={newMcpLabel} placeholder="Blender LOD" required />
            </div>
            <div class="field">
              <label for="nm-ep">URL HTTP</label>
              <input id="nm-ep" class="input mono pill-input" bind:value={newMcpEndpoint} required />
            </div>
          </div>
          <button type="submit" class="btn btn-sm">Ajouter</button>
        </form>
      </details>

      <button id="btn-save-mcp" type="button" class="btn btn-primary btn-sm" onclick={saveMcp} disabled={saving}>
        {saving ? 'Enregistrement...' : 'Enregistrer MCP'}
      </button>
    {:else if subtab === 'perms' && permDraft}
      <div class="table-wrap" style="margin-bottom:14px;">
        <table class="data-table">
          <thead><tr><th>Action</th><th>Décision par défaut</th></tr></thead>
          <tbody>
            {#each Object.entries(permDraft.defaults) as [act, dec]}
              <tr>
                <td class="mono">{act}</td>
                <td>
                  <span class="badge {dec === 'allow' ? 'pass' : dec === 'ask' ? 'warn' : 'fail'}">
                    {DECISION_LABELS[dec] || dec.toUpperCase()}
                  </span>
                </td>
              </tr>
            {/each}
          </tbody>
        </table>
      </div>

      <details class="details-disclosure">
        <summary>Dossiers protégés (JSON brut)</summary>
        <pre class="code-box" style="margin-top:8px;">{JSON.stringify(permDraft.protected_paths, null, 2)}</pre>
      </details>
    {/if}
  </div>
{/if}

<style>
  .sub-box {
    background: var(--bg-elevated);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 14px;
    margin-bottom: 12px;
  }
  .sub-title {
    margin: 0;
    font-family: var(--font-sans);
    font-size: 15px;
    font-weight: 700;
    color: var(--text-primary);
  }
  .preset-pills {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
  }
  .preset-pill {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
  }
  .color-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 8px;
  }
  .color-item {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 6px 12px;
    border-radius: 9999px;
    background: var(--bg-elevated);
    border: 1px solid var(--border-subtle);
    cursor: pointer;
  }
  .tools-wrap {
    display: flex;
    gap: 6px;
    flex-wrap: wrap;
  }
  .tool-toggle {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 5px 10px;
    border-radius: 9999px;
    background: var(--bg-elevated);
    border: 1px solid var(--border-subtle);
    font-size: 12px;
    cursor: pointer;
  }
  .roles-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 12px;
  }
  .role-card {
    background: var(--bg-elevated);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 12px 14px;
  }
  .role-card-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 10px;
    font-family: var(--font-sans);
    font-size: 14px;
  }
  .switch-label {
    display: flex;
    align-items: center;
    gap: 6px;
    font-family: var(--font-sans);
    font-size: 13px;
    cursor: pointer;
  }
  .pill-input {
    border-radius: 9999px;
    padding: 7px 12px;
    font-family: var(--font-sans);
    font-size: 13px;
  }
  .pill-input.mono {
    font-family: var(--font-mono);
    font-size: 12px;
  }
  @media (max-width: 980px) {
    .roles-grid,
    .color-grid {
      grid-template-columns: 1fr;
    }
  }
</style>
