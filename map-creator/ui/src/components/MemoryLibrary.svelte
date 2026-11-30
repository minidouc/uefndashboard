<script>
  import { onMount } from 'svelte';
  import { rpc } from '../lib/rpc.js';

  let { pipelineData, notify } = $props();

  let tab = $state('library');
  let showState = $state(false);
  let query = $state('');
  let category = $state('all');
  let entries = $state([]);
  let lessons = $state([]);
  let loading = $state(false);

  // Add library entry
  let showAddLib = $state(false);
  let libTitle = $state('');
  let libCat = $state('verse_module');
  let libSummary = $state('');
  let libTags = $state('');
  let libProv = $state('validator');
  let libLicense = $state('Studio Internal');
  let libUefn = $state('39.10');
  let libArtifact = $state('');

  // Add lesson
  let showAddLesson = $state(false);
  let newRule = $state('');
  let newIncident = $state('');
  let newLessonProv = $state('human');

  const CATEGORY_FILTERS = [
    { id: 'all', label: 'Toutes catégories' },
    { id: '3d_asset', label: 'Modèles 3D' },
    { id: 'verse_module', label: 'Modules Verse' },
    { id: 'plan_snippet', label: 'Plans types' },
    { id: 'image_prompt', label: "Prompts d'images" },
    { id: 'device_config', label: 'Appareils UEFN' },
    { id: 'model_benchmark', label: 'Benchmarks' }
  ];

  const CATEGORY_LABELS = {
    '3d_asset': 'Modèle 3D',
    verse_module: 'Module Verse',
    plan_snippet: 'Plan type',
    image_prompt: "Prompt d'image",
    device_config: 'Appareil UEFN',
    model_benchmark: 'Benchmark'
  };

  const PROVENANCE_LABELS = {
    human: 'Validé par vous',
    validator: 'Vérifié par test',
    editor_readback: 'Relu dans UEFN'
  };

  const STATUS_META = {
    verified: { label: 'Validé ✓', cls: 'pass' },
    suspect: { label: 'À vérifier', cls: 'warn' },
    retired: { label: 'Obsolète', cls: 'fail' }
  };

  function getCategoryLabel(cat) {
    return CATEGORY_LABELS[cat] || cat;
  }

  function getProvenanceLabel(prov) {
    return PROVENANCE_LABELS[prov] || prov;
  }

  function getStatusMeta(status) {
    return STATUS_META[status] || { label: 'À vérifier', cls: 'warn' };
  }

  async function searchLibrary() {
    loading = true;
    try {
      const res = await rpc('memory.library_search', { query, category });
      entries = res.entries || [];
    } catch (e) {
      notify(e.message, true);
    } finally {
      loading = false;
    }
  }

  async function loadLessons() {
    try {
      const res = await rpc('memory.lessons_list');
      lessons = res.lessons || [];
    } catch (e) {
      notify(e.message, true);
    }
  }

  async function checkStaleness() {
    try {
      const res = await rpc('memory.library_check_staleness');
      notify(`Audit version UEFN ${res.uefn_version} : ${res.flagged_suspect} élément(s) à vérifier.`);
      await searchLibrary();
    } catch (e) {
      notify(e.message, true);
    }
  }

  async function addLibEntry(e) {
    e.preventDefault();
    try {
      await rpc('memory.library_add', {
        id: '',
        category: libCat,
        title: libTitle.trim(),
        summary: libSummary.trim(),
        tags: libTags.split(',').map((t) => t.trim()).filter(Boolean),
        provenance: libProv,
        proof_ref: 'dashboard-manual',
        source_project: pipelineData?.state?.project_slug || 'studio',
        created_at: '',
        uefn_version: libUefn.trim(),
        license: libLicense.trim(),
        memory_kb: null,
        status: 'verified',
        artifact_path: libArtifact.trim() || 'workspace/library/item'
      });
      showAddLib = false;
      libTitle = '';
      libSummary = '';
      libTags = '';
      libArtifact = '';
      notify('Élément ajouté au catalogue.');
      await searchLibrary();
    } catch (e) {
      notify(e.message, true);
    }
  }

  async function addLesson(e) {
    e.preventDefault();
    try {
      await rpc('memory.lessons_add', {
        rule: newRule.trim(),
        incident: newIncident.trim(),
        provenance: newLessonProv
      });
      showAddLesson = false;
      newRule = '';
      newIncident = '';
      notify('Règle ajoutée.');
      await loadLessons();
    } catch (e) {
      notify(e.message, true);
    }
  }

  function handleAddToggle() {
    if (tab === 'library') showAddLib = !showAddLib;
    else showAddLesson = !showAddLesson;
  }

  onMount(() => {
    searchLibrary();
    loadLessons();
  });
</script>

<div class="lib-shell">
  <!-- Single compact top bar -->
  <div class="lib-topbar">
    <div class="pill-tabs" role="tablist" aria-label="Sections de la bibliothèque">
      <button
        id="tab-mem-lib"
        type="button"
        role="tab"
        aria-selected={tab === 'library'}
        class="pill-tab"
        class:active={tab === 'library'}
        onclick={() => (tab = 'library')}
      >
        Catalogue
      </button>
      <button
        id="tab-mem-lessons"
        type="button"
        role="tab"
        aria-selected={tab === 'lessons'}
        class="pill-tab"
        class:active={tab === 'lessons'}
        onclick={() => (tab = 'lessons')}
      >
        Règles d'or
      </button>
    </div>

    {#if tab === 'library'}
      <div class="search-wrap">
        <input
          id="lib-search-input"
          class="input search-input"
          bind:value={query}
          oninput={searchLibrary}
          placeholder="Rechercher dans le catalogue..."
          aria-label="Rechercher dans le catalogue"
        />
      </div>

      <select
        id="lib-cat-select"
        class="select cat-select"
        bind:value={category}
        onchange={searchLibrary}
        aria-label="Filtrer par catégorie"
      >
        {#each CATEGORY_FILTERS as cat}
          <option value={cat.id}>{cat.label}</option>
        {/each}
      </select>
    {/if}

    <div class="topbar-actions">
      <button id="btn-lib-add" type="button" class="btn btn-primary btn-sm" onclick={handleAddToggle}>
        {(tab === 'library' ? showAddLib : showAddLesson) ? 'Fermer' : '+ Ajouter'}
      </button>
      <button
        id="tab-mem-state"
        type="button"
        class="btn btn-ghost btn-sm"
        onclick={() => (showState = !showState)}
      >
        {showState ? 'Masquer JSON' : 'État JSON'}
      </button>
    </div>
  </div>

  {#if showState}
    <div class="state-box">
      <div class="state-box-head">
        <strong>État du projet</strong>
        <div class="state-box-actions">
          <button id="btn-lib-stale" type="button" class="btn btn-sm" onclick={checkStaleness}>
            Audit UEFN
          </button>
          {#if pipelineData}
            <span class="mono state-bytes">{pipelineData.state_bytes} / {pipelineData.max_state_bytes} octets</span>
          {/if}
        </div>
      </div>
      {#if pipelineData}
        <details class="details-disclosure">
          <summary>Contenu brut state.json ({pipelineData.state?.phase || '—'})</summary>
          <pre class="code-box" style="margin-top:8px;">{JSON.stringify(pipelineData.state, null, 2)}</pre>
        </details>
      {:else}
        <p class="helper-text">Aucun projet actif.</p>
      {/if}
    </div>
  {/if}

  {#if tab === 'library'}
    {#if showAddLib}
      <form class="sub-box" onsubmit={addLibEntry}>
        <div class="grid-3">
          <div class="field">
            <label for="la-title">Nom de l'élément</label>
            <input id="la-title" class="input" bind:value={libTitle} placeholder="Ex : Timer de manche Verse" required />
          </div>
          <div class="field">
            <label for="la-cat">Catégorie</label>
            <select id="la-cat" class="select" bind:value={libCat}>
              <option value="verse_module">Modules Verse</option>
              <option value="3d_asset">Modèles 3D</option>
              <option value="plan_snippet">Plans types</option>
              <option value="image_prompt">Prompts d'images</option>
              <option value="device_config">Appareils UEFN</option>
              <option value="model_benchmark">Benchmarks</option>
            </select>
          </div>
          <div class="field">
            <label for="la-prov">Confiance</label>
            <select id="la-prov" class="select" bind:value={libProv}>
              <option value="validator">Vérifié par test</option>
              <option value="editor_readback">Relu dans UEFN</option>
              <option value="human">Validé par vous</option>
            </select>
          </div>
        </div>
        <div class="grid-2">
          <div class="field">
            <label for="la-sum">Description courte</label>
            <input id="la-sum" class="input" bind:value={libSummary} placeholder="À quoi sert cet élément..." required />
          </div>
          <div class="field">
            <label for="la-path">Chemin UEFN</label>
            <input id="la-path" class="input mono" bind:value={libArtifact} placeholder="workspace/library/mon_module.verse" />
          </div>
        </div>
        <details class="details-disclosure" style="margin-bottom:10px;">
          <summary>Options avancées (mots-clés, licence, version UEFN)</summary>
          <div class="grid-3" style="margin-top:10px;">
            <div class="field">
              <label for="la-tags">Mots-clés</label>
              <input id="la-tags" class="input" bind:value={libTags} placeholder="verse, timer, hud" />
            </div>
            <div class="field">
              <label for="la-lic">Licence</label>
              <input id="la-lic" class="input" bind:value={libLicense} required />
            </div>
            <div class="field">
              <label for="la-uefn">Version UEFN</label>
              <input id="la-uefn" class="input mono" bind:value={libUefn} required />
            </div>
          </div>
        </details>
        <div class="form-actions">
          <button type="submit" class="btn btn-primary btn-sm">Enregistrer</button>
        </div>
      </form>
    {/if}

    {#if entries.length > 0}
      <div class="cards-grid">
        {#each entries as entry}
          {@const stMeta = getStatusMeta(entry.status)}
          <article class="asset-card">
            <div class="asset-card-top">
              <span class="badge accent">{getCategoryLabel(entry.category)}</span>
              <span class="badge {stMeta.cls}">{stMeta.label}</span>
            </div>

            <h3 class="asset-title">{entry.title}</h3>
            <p class="asset-summary">{entry.summary}</p>

            <details class="details-disclosure">
              <summary>Infos techniques</summary>
              <div class="tech-details-body">
                <div class="tech-kv">
                  <span>Source</span>
                  <strong>{getProvenanceLabel(entry.provenance)}</strong>
                </div>
                <div class="tech-kv">
                  <span>UEFN</span>
                  <span class="mono">{entry.uefn_version || '—'}</span>
                </div>
                {#if entry.memory_kb}
                  <div class="tech-kv">
                    <span>Mémoire</span>
                    <span class="mono">{entry.memory_kb} Ko</span>
                  </div>
                {/if}
                {#if entry.license}
                  <div class="tech-kv">
                    <span>Licence</span>
                    <span>{entry.license}</span>
                  </div>
                {/if}
                {#if entry.artifact_path}
                  <div class="tech-kv">
                    <span>Chemin</span>
                    <span class="mono tech-path" title={entry.artifact_path}>{entry.artifact_path}</span>
                  </div>
                {/if}
                {#if entry.tags && entry.tags.length > 0}
                  <div class="tech-tags">
                    {#each entry.tags as tag}
                      <span class="tag-chip mono">#{tag}</span>
                    {/each}
                  </div>
                {/if}
              </div>
            </details>
          </article>
        {/each}
      </div>
    {:else}
      <div class="empty-card">
        <strong>{loading ? 'Recherche en cours...' : 'Aucun élément trouvé'}</strong>
        {#if query || category !== 'all'}
          <button
            type="button"
            class="btn btn-sm"
            onclick={() => {
              query = '';
              category = 'all';
              searchLibrary();
            }}
          >
            Réinitialiser les filtres
          </button>
        {/if}
      </div>
    {/if}
  {:else}
    {#if showAddLesson}
      <form class="sub-box" onsubmit={addLesson}>
        <div class="grid-3">
          <div class="field">
            <label for="ls-rule">Règle à retenir</label>
            <input id="ls-rule" class="input" bind:value={newRule} placeholder="Ex : Toujours vérifier le spawn après modification" required />
          </div>
          <div class="field">
            <label for="ls-inc">Incident d'origine</label>
            <input id="ls-inc" class="input" bind:value={newIncident} placeholder="Ex : Joueur coincé au playtest" required />
          </div>
          <div class="field">
            <label for="ls-prov">Source</label>
            <select id="ls-prov" class="select" bind:value={newLessonProv}>
              <option value="human">Validé par vous</option>
              <option value="validator">Vérifié par test</option>
              <option value="editor_readback">Relu dans UEFN</option>
            </select>
          </div>
        </div>
        <div class="form-actions">
          <button id="btn-add-lesson" type="submit" class="btn btn-primary btn-sm">Enregistrer la règle</button>
        </div>
      </form>
    {/if}

    {#if lessons.length > 0}
      <div class="lessons-list">
        {#each lessons as lesson}
          <article class="lesson-card">
            <div class="lesson-head">
              <span class="badge pass">{getProvenanceLabel(lesson.provenance)}</span>
              <span class="mono lesson-id">{lesson.id}</span>
            </div>
            <p class="lesson-rule">{lesson.rule}</p>
            <p class="lesson-incident">{lesson.incident}</p>
          </article>
        {/each}
      </div>
    {:else}
      <div class="empty-card">
        <strong>Aucune règle enregistrée</strong>
      </div>
    {/if}
  {/if}
</div>

<style>
  .lib-shell {
    display: flex;
    flex-direction: column;
    gap: 16px;
  }
  .lib-topbar {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 10px 14px;
  }
  .search-wrap {
    flex: 1;
    min-width: 200px;
  }
  .search-input {
    font-family: var(--font-sans);
    font-size: 13px;
    border-radius: var(--radius-pill);
    padding: 7px 14px;
  }
  .cat-select {
    width: auto;
    border-radius: var(--radius-pill);
    padding: 7px 12px;
    font-size: 13px;
  }
  .topbar-actions {
    display: flex;
    align-items: center;
    gap: 6px;
    margin-left: auto;
  }
  .state-box {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 14px 16px;
    display: flex;
    flex-direction: column;
    gap: 10px;
  }
  .state-box-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    flex-wrap: wrap;
  }
  .state-box-actions {
    display: flex;
    align-items: center;
    gap: 10px;
  }
  .state-bytes {
    font-size: 12px;
    color: var(--text-secondary);
  }
  .sub-box {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 16px;
  }
  .form-actions {
    display: flex;
    justify-content: flex-end;
    margin-top: 4px;
  }
  .cards-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(290px, 1fr));
    gap: 14px;
  }
  .asset-card {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 16px;
    display: flex;
    flex-direction: column;
    gap: 10px;
    transition: border-color 0.14s ease;
  }
  .asset-card:hover {
    border-color: var(--border-strong);
  }
  .asset-card-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
  }
  .asset-title {
    margin: 0;
    font-family: var(--font-sans);
    font-size: 15px;
    font-weight: 700;
    color: var(--text-primary);
    line-height: 1.35;
  }
  .asset-summary {
    margin: 0;
    font-family: var(--font-sans);
    font-size: 13px;
    line-height: 1.5;
    color: var(--text-secondary);
    display: -webkit-box;
    -webkit-line-clamp: 2;
    line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
  }
  .tech-details-body {
    margin-top: 8px;
    display: flex;
    flex-direction: column;
    gap: 6px;
    font-size: 12px;
    color: var(--text-secondary);
  }
  .tech-kv {
    display: flex;
    justify-content: space-between;
    gap: 10px;
  }
  .tech-path {
    max-width: 65%;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
  }
  .tech-tags {
    display: flex;
    gap: 5px;
    flex-wrap: wrap;
    margin-top: 2px;
  }
  .tag-chip {
    font-size: 11px;
    padding: 1px 7px;
    border-radius: var(--radius-pill);
    background: var(--bg-elevated);
    border: 1px solid var(--border-subtle);
    color: var(--text-secondary);
  }
  .lessons-list {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
    gap: 12px;
  }
  .lesson-card {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 16px;
    display: flex;
    flex-direction: column;
    gap: 8px;
  }
  .lesson-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
  }
  .lesson-id {
    font-size: 11px;
    color: var(--text-secondary);
  }
  .lesson-rule {
    margin: 0;
    font-family: var(--font-sans);
    font-size: 14px;
    font-weight: 600;
    line-height: 1.5;
    color: var(--text-primary);
  }
  .lesson-incident {
    margin: 0;
    font-family: var(--font-sans);
    font-size: 13px;
    color: var(--text-secondary);
  }
</style>
