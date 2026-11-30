<script>
  import { rpc } from '../lib/rpc.js';
  import { FALLBACK_PHASES, getPhaseGuide } from '../lib/studioData.js';

  let {
    projects,
    activeProject,
    pipelineData,
    health: _health = null,
    deliverables: _deliverables = [],
    onOpenProject,
    onRefresh,
    notify
  } = $props();

  let searchQuery = $state('');
  let statusFilter = $state('all');
  let showCreateModal = $state(false);
  let newSlug = $state('');
  let newTitle = $state('');
  let newMode = $state('production');
  let slugManuallyEdited = $state(false);
  let creating = $state(false);

  const STAGE_FILTERS = [
    { id: 'all', label: 'Tous' },
    { id: 'sur_papier', label: 'Sur papier' },
    { id: 'en_gris', label: 'Boîte grise' },
    { id: 'en_vrai', label: 'Production' }
  ];

  let phases = $derived(pipelineData?.phases?.length ? pipelineData.phases : FALLBACK_PHASES);

  function slugifyTitle(value) {
    return String(value || '')
      .normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '')
      .toLowerCase()
      .replace(/[^a-z0-9]+/g, '-')
      .replace(/^-+|-+$/g, '')
      .slice(0, 48);
  }

  function openCreateModal() {
    newTitle = '';
    newSlug = '';
    newMode = 'production';
    slugManuallyEdited = false;
    showCreateModal = true;
  }

  function closeCreateModal() {
    showCreateModal = false;
  }

  function handleTitleInput(e) {
    newTitle = e.currentTarget.value;
    if (!slugManuallyEdited) {
      newSlug = slugifyTitle(newTitle);
    }
  }

  function handleSlugInput(e) {
    newSlug = e.currentTarget.value;
    slugManuallyEdited = newSlug.trim().length > 0;
  }

  let enrichedProjects = $derived(
    (projects.length ? projects : [activeProject]).map((slug) => {
      const isCurrent = slug === activeProject;
      const st = isCurrent ? pipelineData?.state : null;
      const phaseIdx = st ? Math.max(0, phases.findIndex((p) => p.id === st.phase)) : 0;
      const pct = st ? Math.round(((phaseIdx + 1) / phases.length) * 100) : 12;
      const phaseObj = phases[phaseIdx] || phases[0];
      const guide = getPhaseGuide(phaseObj);
      const stage = phaseObj?.stage || guide?.stage || 'sur_papier';
      return {
        slug,
        title: st?.title || slug.replace(/-/g, ' ').replace(/\b\w/g, (c) => c.toUpperCase()),
        pitch: isCurrent
          ? 'Quartier esplanade brutaliste et chaleureux : escalade, grappin et activation de balises.'
          : 'Île UEFN prête à être ouverte et pilotée étape par étape dans le Studio.',
        phaseCode: phaseObj?.code || guide?.code || '0',
        phaseLabel: phaseObj?.label || guide?.shortLabel || 'Idéation & Cadrage',
        stage,
        progressPct: pct,
        isCurrent
      };
    })
  );

  let filteredProjects = $derived(
    enrichedProjects.filter((p) => {
      const q = searchQuery.trim().toLowerCase();
      const matchQ =
        !q ||
        p.title.toLowerCase().includes(q) ||
        p.slug.toLowerCase().includes(q) ||
        p.pitch.toLowerCase().includes(q) ||
        p.phaseLabel.toLowerCase().includes(q);
      const matchStatus = statusFilter === 'all' || p.stage === statusFilter;
      return matchQ && matchStatus;
    })
  );

  async function handleCreateProject(e) {
    e.preventDefault();
    const rawSource = newSlug.trim() || newTitle.trim();
    const cleanSlug = slugifyTitle(rawSource);
    if (!cleanSlug) {
      notify('Indiquez un nom de map valide pour générer le dossier du projet.', true);
      return;
    }
    creating = true;
    try {
      await rpc('project.create', {
        slug: cleanSlug,
        title: newTitle.trim() || cleanSlug,
        mode: newMode
      });
      showCreateModal = false;
      newSlug = '';
      newTitle = '';
      slugManuallyEdited = false;
      notify(`Projet « ${cleanSlug} » créé et initialisé à l'étape 0.`);
      await onRefresh();
      await onOpenProject(cleanSlug);
    } catch (err) {
      notify(err.message, true);
    } finally {
      creating = false;
    }
  }

  function handleWindowKeydown(e) {
    if (showCreateModal && e.key === 'Escape') {
      closeCreateModal();
    }
  }
</script>

<svelte:window onkeydown={handleWindowKeydown} />

<!-- Single Airy Top Bar -->
<header class="hub-header">
  <h1 class="hub-title">Mes projets</h1>

  <div class="hub-controls">
    <div class="search-pill-wrap">
      <span class="search-icon" aria-hidden="true">⌕</span>
      <input
        id="hub-search-input"
        type="text"
        class="search-pill-input"
        bind:value={searchQuery}
        placeholder="Rechercher…"
        aria-label="Rechercher un projet"
      />
    </div>

    <div class="pill-tabs hub-stage-filter" role="tablist" aria-label="Filtrer par grande étape">
      {#each STAGE_FILTERS as opt}
        <button
          type="button"
          role="tab"
          aria-selected={statusFilter === opt.id}
          class="pill-tab"
          class:active={statusFilter === opt.id}
          onclick={() => (statusFilter = opt.id)}
        >
          {opt.label}
        </button>
      {/each}
    </div>

    <button type="button" id="btn-hub-new-project" class="btn btn-primary" onclick={openCreateModal}>
      + Nouveau projet
    </button>
  </div>
</header>

<!-- Projects Grid -->
{#if filteredProjects.length === 0}
  <div class="empty-card">
    <strong>Aucun projet ne correspond à votre recherche.</strong>
    <button
      type="button"
      class="btn btn-sm"
      onclick={() => {
        searchQuery = '';
        statusFilter = 'all';
      }}
    >
      Réinitialiser les filtres
    </button>
  </div>
{:else}
  <div class="projects-grid">
    {#each filteredProjects as proj}
      <article class="project-card" class:active={proj.isCurrent}>
        <div class="proj-thumb">
          <span class="badge mono proj-step-badge">Étape {proj.phaseCode}</span>
          <svg viewBox="0 0 320 128" class="proj-iso-svg" aria-hidden="true">
            <defs>
              <pattern id="iso-{proj.slug}" width="20" height="20" patternUnits="userSpaceOnUse">
                <path d="M 20 0 L 0 0 0 20" fill="none" stroke="rgba(0,255,194,0.07)" stroke-width="1" />
              </pattern>
            </defs>
            <rect width="320" height="128" fill="url(#iso-{proj.slug})" />
            <polygon points="160,20 242,64 160,108 78,64" fill="rgba(0,255,194,0.05)" stroke="#00FFC2" stroke-width="1.3" />
            <polygon points="160,36 212,64 160,92 108,64" fill="rgba(236,178,255,0.07)" stroke="#ECB2FF" stroke-width="1.1" />
            <circle cx="160" cy="64" r="6" fill="#00FFC2" opacity="0.85" />
          </svg>
        </div>

        <div class="proj-body">
          <h3>{proj.title}</h3>
          <p class="proj-pitch">{proj.pitch}</p>
        </div>

        <div class="proj-footer">
          <div
            class="tl-track"
            role="progressbar"
            aria-label="Avancement de {proj.title}"
            aria-valuenow={proj.progressPct}
            aria-valuemin="0"
            aria-valuemax="100"
          >
            <div class="tl-fill" style="width:{proj.progressPct}%;"></div>
          </div>
          <button type="button" class="btn btn-primary btn-sm" onclick={() => onOpenProject(proj.slug)}>
            Ouvrir →
          </button>
        </div>
      </article>
    {/each}
  </div>
{/if}

<!-- Modal: Create New UEFN Project -->
{#if showCreateModal}
  <div class="create-backdrop">
    <button
      type="button"
      class="create-backdrop-hit"
      aria-label="Fermer la fenêtre de création"
      onclick={closeCreateModal}
    ></button>
    <div
      class="create-modal"
      role="dialog"
      aria-modal="true"
      aria-label="Créer un nouveau projet"
      tabindex="-1"
    >
      <form onsubmit={handleCreateProject}>
        <div class="panel-header">
          <h2 class="panel-title">Nouveau projet</h2>
          <button type="button" class="btn btn-ghost btn-sm" aria-label="Fermer" onclick={closeCreateModal}>✕</button>
        </div>

        <div class="field">
          <label for="np-title">Nom de votre map</label>
          <input
            id="np-title"
            class="input"
            value={newTitle}
            oninput={handleTitleInput}
            placeholder="Ex : Cyber Arena 1v1"
            required
          />
        </div>

        <details class="details-disclosure">
          <summary>Options avancées : dossier &amp; mode</summary>

          <div class="field">
            <label for="np-slug">Identifiant du dossier (slug)</label>
            <input
              id="np-slug"
              class="input mono"
              value={newSlug}
              oninput={handleSlugInput}
              placeholder="cyber-arena-1v1"
            />
          </div>

          <div class="field">
            <label for="np-mode">Mode de création</label>
            <select id="np-mode" class="select" bind:value={newMode}>
              <option value="production">Production (étapes 0 → 9)</option>
              <option value="prototype">Prototype (étapes rapides)</option>
            </select>
          </div>
        </details>

        <div class="modal-actions">
          <button type="button" class="btn btn-sm" onclick={closeCreateModal}>Annuler</button>
          <button type="submit" class="btn btn-primary btn-sm" disabled={creating}>
            {creating ? 'Création…' : 'Créer →'}
          </button>
        </div>
      </form>
    </div>
  </div>
{/if}

<style>
  .hub-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 20px;
    flex-wrap: wrap;
    margin-bottom: 28px;
  }
  .hub-title {
    margin: 0;
    font-family: var(--font-sans);
    font-size: 24px;
    font-weight: 700;
    letter-spacing: -0.02em;
    color: var(--text-primary);
    line-height: 1.2;
  }
  .hub-controls {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
  }
  .search-pill-wrap {
    width: 210px;
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 0 14px;
    height: 36px;
    border-radius: var(--radius-pill);
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    transition: border-color 0.14s ease, box-shadow 0.14s ease;
  }
  .search-pill-wrap:focus-within {
    border-color: var(--accent);
    box-shadow: 0 0 0 1px var(--accent), 0 0 12px rgba(0, 255, 194, 0.16);
  }
  .search-icon {
    color: var(--text-secondary);
    font-size: 15px;
    line-height: 1;
  }
  .search-pill-input {
    width: 100%;
    border: none;
    background: transparent;
    color: var(--text-primary);
    font-family: var(--font-sans);
    font-size: 13px;
    outline: none;
  }
  .search-pill-input::placeholder {
    color: var(--text-secondary);
    opacity: 0.75;
  }
  .hub-stage-filter :global(.pill-tab) {
    padding: 5px 12px;
    font-size: 12px;
  }

  .projects-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
    gap: 20px;
  }
  .project-card {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-lg);
    overflow: hidden;
    display: flex;
    flex-direction: column;
    transition: border-color 0.16s ease, transform 0.14s ease, box-shadow 0.16s ease;
  }
  .project-card:hover,
  .project-card.active {
    border-color: var(--accent);
    box-shadow: 0 0 24px rgba(0, 255, 194, 0.08);
    transform: translateY(-2px);
  }
  .proj-thumb {
    position: relative;
    height: 128px;
    background: var(--bg-canvas);
    border-bottom: 1px solid var(--border-subtle);
    overflow: hidden;
  }
  .proj-step-badge {
    position: absolute;
    top: 12px;
    right: 12px;
    z-index: 2;
  }
  .proj-iso-svg {
    width: 100%;
    height: 100%;
    display: block;
  }
  .proj-body {
    padding: 18px 20px 14px;
    flex: 1;
    display: flex;
    flex-direction: column;
    gap: 8px;
  }
  .proj-body h3 {
    margin: 0;
    font-size: 17px;
    font-weight: 700;
    color: var(--text-primary);
    line-height: 1.3;
  }
  .proj-pitch {
    margin: 0;
    font-family: var(--font-sans);
    font-size: 13.5px;
    color: var(--text-secondary);
    line-height: 1.5;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
  }
  .proj-footer {
    padding: 14px 20px;
    border-top: 1px solid var(--border-subtle);
    display: flex;
    align-items: center;
    gap: 14px;
  }
  .tl-track {
    flex: 1;
    height: 5px;
    border-radius: var(--radius-pill);
    background: var(--bg-elevated);
    overflow: hidden;
  }
  .tl-fill {
    height: 100%;
    background: var(--accent);
    border-radius: var(--radius-pill);
  }

  .create-backdrop {
    position: fixed;
    inset: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 20px;
    z-index: 95;
  }
  .create-backdrop-hit {
    position: fixed;
    inset: 0;
    border: none;
    padding: 0;
    margin: 0;
    background: rgba(0, 0, 0, 0.72);
    backdrop-filter: blur(4px);
    cursor: pointer;
  }
  .create-modal {
    position: relative;
    z-index: 1;
    width: 100%;
    max-width: 460px;
    background: var(--bg-surface);
    border: 1px solid var(--border-strong);
    border-radius: var(--radius-lg);
    padding: 24px 26px;
    box-shadow: 0 24px 60px rgba(0, 0, 0, 0.65);
  }
  .modal-actions {
    display: flex;
    justify-content: flex-end;
    gap: 8px;
    margin-top: 20px;
  }
</style>
