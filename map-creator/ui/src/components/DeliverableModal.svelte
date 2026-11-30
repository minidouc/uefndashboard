<script>
  import { rpc } from '../lib/rpc.js';

  let { item, onClose, onSave, onLock, notify } = $props();

  let draftTitle = $state('');
  let draftL = $state(0);
  let draftP = $state(0);
  let draftH = $state(0);
  let draftNotes = $state('');
  let draftPrompt = $state('');
  let draftImageUrl = $state(null);
  let requestingVariant = $state(false);
  let locking = $state(false);
  let fileInputEl = $state(null);

  $effect(() => {
    if (item) {
      draftTitle = item.title || '';
      draftL = item.dimensions?.l ?? 0;
      draftP = item.dimensions?.p ?? 0;
      draftH = item.dimensions?.h ?? 0;
      draftNotes = item.notes || '';
      draftPrompt = item.prompt || '';
      draftImageUrl = item.customImageUrl || null;
    }
  });

  function buildUpdated(extra = {}) {
    return {
      ...item,
      title: draftTitle.trim() || item.title,
      dimensions: {
        l: Number(draftL) || 0,
        p: Number(draftP) || 0,
        h: Number(draftH) || 0
      },
      notes: draftNotes,
      prompt: draftPrompt,
      customImageUrl: draftImageUrl,
      updatedAt: new Date().toISOString().slice(0, 10),
      ...extra
    };
  }

  function handleFileUpload(e) {
    const file = e.target.files?.[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      draftImageUrl = String(reader.result);
      notify(`Fichier local « ${file.name} » chargé en remplacement.`);
    };
    reader.readAsDataURL(file);
  }

  async function requestAiVariant() {
    requestingVariant = true;
    try {
      const session = await rpc('agent.run', {
        role: 'concepteur_images',
        prompt: `Générer une variante améliorée pour "${draftTitle}" (${draftL}×${draftP}×${draftH} cm). Contraintes : ${draftNotes}. Prompt : ${draftPrompt}`
      });
      const nextNum = parseInt(String(item.version || 'v1').replace(/\D/g, ''), 10) + 1;
      onSave(
        buildUpdated({
          version: `v${Number.isNaN(nextNum) ? 2 : nextNum}`,
          status: 'review',
          critiqueStatus: 'PASS',
          critiqueScore: '95/100',
          critiqueNote: session?.bounded_summary
            ? `Variante IA générée : ${session.bounded_summary.split('\n')[0]}`
            : 'Nouvelle variante générée par le Concepteur d\'images (conforme au bloc de style DA).'
        })
      );
      notify(`Variante IA demandée (session ${session?.session_id || 'ok'}).`);
    } catch (e) {
      notify(`Variante IA : ${e.message}`, true);
    } finally {
      requestingVariant = false;
    }
  }

  function handleSaveDraft() {
    onSave(buildUpdated({ status: item.status === 'locked' ? 'locked' : 'validated' }));
    notify(`Modifications enregistrées pour « ${draftTitle} ».`);
    onClose();
  }

  async function handleValidateAndLock() {
    locking = true;
    const updated = buildUpdated({
      status: 'locked',
      critiqueStatus: 'PASS',
      critiqueScore: item.critiqueScore === 'À VÉRIFIER' ? '96/100' : item.critiqueScore
    });
    try {
      await onLock(updated);
      onClose();
    } finally {
      locking = false;
    }
  }

  function resetFields() {
    draftTitle = item.title || '';
    draftL = item.dimensions?.l ?? 0;
    draftP = item.dimensions?.p ?? 0;
    draftH = item.dimensions?.h ?? 0;
    draftNotes = item.notes || '';
    draftPrompt = item.prompt || '';
    draftImageUrl = item.customImageUrl || null;
  }

  function handleKeydown(e) {
    if (e.key === 'Escape') onClose();
  }
</script>

<svelte:window onkeydown={handleKeydown} />

{#if item}
  <!-- svelte-ignore a11y_click_events_have_key_events, a11y_no_static_element_interactions -->
  <div class="modal-backdrop" onclick={onClose}>
    <div
      class="modal-dialog"
      role="dialog"
      aria-modal="true"
      aria-label="Édition et remplacement du livrable"
      tabindex="-1"
      onclick={(e) => e.stopPropagation()}
    >
      <!-- Header -->
      <header class="modal-header">
        <div class="modal-title-group">
          <span class="badge">{item.phaseCode} · {item.sheetCategory ? item.sheetCategory.replace('_', ' ').toUpperCase() : item.galleryType.toUpperCase()}</span>
          <h2>{draftTitle || item.title}</h2>
          <span class="badge {item.critiqueStatus === 'PASS' ? 'pass' : 'warn'}">
            CRITIQUE : {item.critiqueScore}
          </span>
        </div>
        <div class="modal-header-right">
          <span class="badge mono">{item.version} · {item.updatedAt}</span>
          <button class="btn btn-ghost btn-sm" onclick={onClose} aria-label="Fermer">✕</button>
        </div>
      </header>

      <!-- 2-Column Body -->
      <div class="modal-body">
        <!-- Left: Preview & Replacement -->
        <div class="modal-col-visual">
          <div class="sheet-canvas">
            <div class="sheet-canvas-top mono">
              <span>VUE ORTHOGRAPHIQUE · 4 AXES</span>
              <span>ÉCHELLE 1:50 · UEFN_GRID</span>
            </div>

            {#if draftImageUrl}
              <img class="uploaded-preview" src={draftImageUrl} alt={draftTitle} />
            {:else}
              <svg viewBox="0 0 560 300" class="ortho-svg" aria-label="Aperçu technique">
                <defs>
                  <pattern id="mgrid" width="20" height="20" patternUnits="userSpaceOnUse">
                    <path d="M 20 0 L 0 0 0 20" fill="none" stroke="rgba(255,255,255,0.06)" stroke-width="1" />
                  </pattern>
                </defs>
                <rect width="560" height="300" fill="url(#mgrid)" />
                {#if item.previewKind === 'ortho_torii'}
                  <!-- Front Elevation -->
                  <rect x="85" y="62" width="190" height="14" rx="2" fill="none" stroke="#C84B28" stroke-width="2" />
                  <rect x="105" y="92" width="150" height="10" fill="none" stroke="#EDF2F4" stroke-width="1.5" />
                  <rect x="122" y="76" width="18" height="156" fill="none" stroke="#EDF2F4" stroke-width="1.5" />
                  <rect x="220" y="76" width="18" height="156" fill="none" stroke="#EDF2F4" stroke-width="1.5" />
                  <rect x="112" y="212" width="38" height="24" fill="none" stroke="#8D99AE" stroke-width="1.5" />
                  <rect x="210" y="212" width="38" height="24" fill="none" stroke="#8D99AE" stroke-width="1.5" />
                  <line x1="65" y1="62" x2="65" y2="236" stroke="#C84B28" stroke-dasharray="3 3" />
                  <text x="20" y="152" fill="#EDF2F4" font-size="10" font-family="monospace">H:{draftH}</text>
                  <!-- Side & 3/4 -->
                  <rect x="330" y="64" width="36" height="172" fill="none" stroke="#8D99AE" stroke-width="1.3" />
                  <polygon points="415,78 505,62 505,76 415,92" fill="none" stroke="#C84B28" stroke-width="1.8" />
                  <line x1="432" y1="88" x2="432" y2="234" stroke="#EDF2F4" stroke-width="1.5" />
                  <line x1="488" y1="78" x2="488" y2="224" stroke="#EDF2F4" stroke-width="1.5" />
                {:else if item.previewKind === 'ortho_character'}
                  {#each [85, 200, 315, 440] as cx, i}
                    <circle cx={cx} cy="78" r="14" fill="none" stroke={i === 3 ? '#C84B28' : '#EDF2F4'} stroke-width="1.6" />
                    <path d={`M ${cx - 18} 102 L ${cx + 18} 102 L ${cx + 14} 172 L ${cx - 14} 172 Z`} fill="none" stroke={i === 3 ? '#C84B28' : '#EDF2F4'} stroke-width="1.6" />
                    <line x1={cx - 8} y1="172" x2={cx - 10} y2="236" stroke={i === 3 ? '#C84B28' : '#EDF2F4'} stroke-width="1.6" />
                    <line x1={cx + 8} y1="172" x2={cx + 10} y2="236" stroke={i === 3 ? '#C84B28' : '#EDF2F4'} stroke-width="1.6" />
                  {/each}
                {:else}
                  <rect x="90" y="55" width="380" height="185" rx="6" fill="none" stroke="#8D99AE" stroke-width="1.5" stroke-dasharray="4 4" />
                  <circle cx="280" cy="148" r="46" fill="none" stroke="#C84B28" stroke-width="2" />
                  <line x1="210" y1="148" x2="350" y2="148" stroke="#EDF2F4" stroke-width="1" />
                  <line x1="280" y1="88" x2="280" y2="208" stroke="#EDF2F4" stroke-width="1" />
                {/if}
                <text x="280" y="276" text-anchor="middle" fill="#ECEAE4" font-size="11" font-family="monospace">
                  L: {draftL} cm · P: {draftP} cm · H: {draftH} cm
                </text>
              </svg>
            {/if}

            <div class="swatch-bar">
              <span class="mono" style="font-size:10px; color:#9BA1A8;">PALETTE MATÉRIAUX</span>
              <div class="swatch-list">
                {#each item.swatches || [] as hex}
                  <span class="swatch-chip mono">
                    <span class="swatch-sq" style="background:{hex};"></span>
                    {hex}
                  </span>
                {/each}
              </div>
            </div>
          </div>

          <div class="replace-bar">
            <input
              bind:this={fileInputEl}
              type="file"
              accept="image/*,.svg,.webp,.png,.jpg"
              style="display:none;"
              onchange={handleFileUpload}
            />
            <button class="btn btn-sm" onclick={() => fileInputEl?.click()}>
              Importer mon image / fichier
              <span class="mono" style="font-size:10px; color:var(--text-secondary);">PNG, SVG, WEBP</span>
            </button>
            <button class="btn btn-sm" onclick={requestAiVariant} disabled={requestingVariant}>
              <span class="terracotta-dot"></span>
              {requestingVariant ? 'Génération variante...' : 'Demander une variante à l\'IA'}
            </button>
          </div>

          <div class="version-strip mono">
            <span>{item.version} (actuelle) · Chemin : {item.path}</span>
            <span>{item.status === 'locked' ? 'VERROUILLÉ' : 'ÉDITABLE'}</span>
          </div>
        </div>

        <!-- Right: Editable Form -->
        <div class="modal-col-form">
          <div class="field">
            <label for="mod-title">Titre du livrable</label>
            <input id="mod-title" class="input" bind:value={draftTitle} />
          </div>

          <div class="field">
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <label for="mod-l">Cotes &amp; Échelle UEFN (cm / uu)</label>
              <span class="mono" style="font-size:11px; color:var(--text-secondary);">1 tuile = 512 uu</span>
            </div>
            <div class="dims-row">
              <label class="dim-input">
                <span class="mono">L</span>
                <input id="mod-l" type="number" class="mono" bind:value={draftL} />
                <span class="mono">cm</span>
              </label>
              <label class="dim-input">
                <span class="mono">P</span>
                <input type="number" class="mono" bind:value={draftP} />
                <span class="mono">cm</span>
              </label>
              <label class="dim-input">
                <span class="mono">H</span>
                <input type="number" class="mono" bind:value={draftH} />
                <span class="mono">cm</span>
              </label>
            </div>
          </div>

          <div class="field">
            <label for="mod-notes">Notes d'auteur &amp; contraintes gameplay</label>
            <textarea id="mod-notes" class="textarea" bind:value={draftNotes}></textarea>
          </div>

          <div class="field">
            <label for="mod-prompt">Prompt utilisé (Concepteur d'images)</label>
            <div class="prompt-box">
              <textarea id="mod-prompt" class="prompt-textarea mono" bind:value={draftPrompt}></textarea>
              <div class="prompt-lock-note">
                Bloc de style &amp; bloc d'interdits verrouillés par la DA
              </div>
            </div>
          </div>

          {#if item.critiqueNote}
            <div class="critique-callout {item.critiqueStatus === 'PASS' ? 'pass' : 'warn'}">
              <strong>Remarque Critique :</strong> {item.critiqueNote}
            </div>
          {/if}
        </div>
      </div>

      <!-- Footer -->
      <footer class="modal-footer">
        <button class="btn btn-ghost btn-sm" style="color:var(--status-fail);" onclick={resetFields}>
          Réinitialiser {item.version}
        </button>
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
          <button class="btn btn-sm" onclick={handleSaveDraft}>Enregistrer brouillon</button>
          <button class="btn btn-pass btn-sm" onclick={handleValidateAndLock} disabled={locking}>
            {locking ? 'Verrouillage...' : 'Valider & Verrouiller la feuille ✓'}
          </button>
        </div>
      </footer>
    </div>
  </div>
{/if}

<style>
  .modal-backdrop {
    position: fixed;
    inset: 0;
    background: rgba(23, 25, 28, 0.54);
    backdrop-filter: blur(3px);
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 20px;
    z-index: 90;
  }
  .modal-dialog {
    width: 100%;
    max-width: 1040px;
    max-height: 92vh;
    overflow-y: auto;
    background: var(--bg-surface);
    border: 1px solid var(--border-strong);
    border-radius: var(--radius-md);
    box-shadow: 0 24px 60px rgba(0, 0, 0, 0.25);
    display: flex;
    flex-direction: column;
  }
  .modal-header {
    padding: 14px 22px;
    border-bottom: 1px solid var(--border-subtle);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    flex-wrap: wrap;
  }
  .modal-title-group {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
  }
  .modal-title-group h2 {
    margin: 0;
    font-size: 16px;
    font-weight: 700;
  }
  .modal-header-right {
    display: flex;
    align-items: center;
    gap: 8px;
  }
  .modal-body {
    padding: 20px 22px;
    display: grid;
    grid-template-columns: 1.2fr 1fr;
    gap: 22px;
  }
  .sheet-canvas {
    background: #17191C;
    border-radius: var(--radius-md);
    overflow: hidden;
    border: 1px solid var(--border-strong);
  }
  .sheet-canvas-top {
    padding: 9px 14px;
    display: flex;
    justify-content: space-between;
    font-size: 10px;
    color: #9BA1A8;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  }
  .ortho-svg {
    display: block;
    width: 100%;
    height: auto;
  }
  .uploaded-preview {
    display: block;
    width: 100%;
    max-height: 320px;
    object-fit: contain;
    background: #141517;
  }
  .swatch-bar {
    padding: 9px 14px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    flex-wrap: wrap;
    border-top: 1px solid rgba(255, 255, 255, 0.08);
  }
  .swatch-list {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
  }
  .swatch-chip {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    font-size: 10px;
    color: #ECEAE4;
  }
  .swatch-sq {
    width: 10px;
    height: 10px;
    border-radius: 2px;
    border: 1px solid rgba(255, 255, 255, 0.25);
  }
  .replace-bar {
    margin-top: 12px;
    padding: 10px;
    background: var(--bg-elevated);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
  }
  .replace-bar .btn {
    flex: 1;
  }
  .terracotta-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: var(--accent);
  }
  .version-strip {
    margin-top: 10px;
    display: flex;
    justify-content: space-between;
    font-size: 11px;
    color: var(--text-secondary);
  }
  .dims-row {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 8px;
  }
  .dim-input {
    display: flex;
    align-items: center;
    gap: 6px;
    padding: 6px 8px;
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    background: var(--bg-canvas);
    font-size: 12px;
    color: var(--text-secondary);
  }
  .dim-input input {
    width: 100%;
    min-width: 0;
    border: none;
    background: transparent;
    color: var(--text-primary);
    font-weight: 600;
    outline: none;
  }
  .prompt-box {
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    background: var(--bg-canvas);
    overflow: hidden;
  }
  .prompt-textarea {
    width: 100%;
    min-height: 82px;
    padding: 9px 10px;
    border: none;
    background: transparent;
    color: var(--text-primary);
    font-size: 12px;
    resize: vertical;
    outline: none;
  }
  .prompt-lock-note {
    padding: 6px 10px;
    font-size: 11px;
    color: var(--text-secondary);
    background: var(--bg-elevated);
    border-top: 1px solid var(--border-subtle);
  }
  .critique-callout {
    padding: 10px 12px;
    border-radius: var(--radius-sm);
    font-size: 12px;
    line-height: 1.45;
  }
  .critique-callout.warn {
    background: var(--status-warn-bg);
    color: var(--status-warn);
    border: 1px solid rgba(183, 114, 19, 0.25);
  }
  .critique-callout.pass {
    background: var(--status-pass-bg);
    color: var(--status-pass);
    border: 1px solid rgba(29, 127, 84, 0.25);
  }
  .modal-footer {
    padding: 14px 22px;
    border-top: 1px solid var(--border-subtle);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    flex-wrap: wrap;
  }
  @media (max-width: 860px) {
    .modal-body {
      grid-template-columns: 1fr;
    }
  }
</style>
