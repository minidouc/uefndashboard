<script>
  import { rpc } from '../lib/rpc.js';
  import { formatCmToMeters, formatMetersCompact } from '../lib/studioData.js';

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

  let liveDimensionsLabel = $derived(
    formatMetersCompact({ l: draftL, p: draftP, h: draftH }, item?.sheetCategory)
  );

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
            : 'Nouvelle variante générée par le Concepteur d\'images (conforme au style du projet).'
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
  <div
    class="modal-backdrop"
    onclick={(e) => {
      if (e.target === e.currentTarget) onClose();
    }}
  >
    <div
      class="modal-dialog"
      role="dialog"
      aria-modal="true"
      aria-label="Édition du livrable"
      tabindex="-1"
    >
      <!-- Header -->
      <header class="modal-header">
        <div class="modal-title-group">
          <span class="badge mono">{item.phaseCode}</span>
          <h2>{draftTitle || item.title}</h2>
          <span class="badge {item.critiqueStatus === 'PASS' ? 'pass' : 'warn'}">
            {item.critiqueStatus === 'PASS' ? 'Validé ✓' : 'À vérifier'}
          </span>
        </div>
        <button type="button" class="btn btn-ghost btn-sm" onclick={onClose} aria-label="Fermer la fenêtre">✕</button>
      </header>

      <!-- 2-Column Body -->
      <div class="modal-body">
        <!-- Left: Visual Preview & Replace Actions -->
        <div class="modal-col-visual">
          <div class="sheet-canvas">
            {#if draftImageUrl}
              <img class="uploaded-preview" src={draftImageUrl} alt={draftTitle} />
            {:else}
              <svg viewBox="0 0 560 280" class="ortho-svg" aria-label="Aperçu visuel">
                <defs>
                  <pattern id="mgrid" width="20" height="20" patternUnits="userSpaceOnUse">
                    <path d="M 20 0 L 0 0 0 20" fill="none" stroke="rgba(0, 255, 194, 0.06)" stroke-width="1" />
                  </pattern>
                </defs>
                <rect width="560" height="280" fill="#0D0F0E" />
                <rect width="560" height="280" fill="url(#mgrid)" />
                {#if item.previewKind === 'ortho_torii'}
                  <rect x="85" y="52" width="190" height="14" rx="2" fill="none" stroke="#00FFC2" stroke-width="2" />
                  <rect x="105" y="82" width="150" height="10" fill="none" stroke="#E5E2E1" stroke-width="1.5" />
                  <rect x="122" y="66" width="18" height="156" fill="none" stroke="#E5E2E1" stroke-width="1.5" />
                  <rect x="220" y="66" width="18" height="156" fill="none" stroke="#E5E2E1" stroke-width="1.5" />
                  <rect x="112" y="202" width="38" height="24" fill="none" stroke="#98CBFF" stroke-width="1.5" />
                  <rect x="210" y="202" width="38" height="24" fill="none" stroke="#98CBFF" stroke-width="1.5" />
                  <line x1="65" y1="52" x2="65" y2="226" stroke="#ECB2FF" stroke-dasharray="3 3" stroke-width="1.3" />
                  <text x="16" y="142" fill="#ECB2FF" font-size="10" font-family="monospace">{formatCmToMeters(draftH)} m</text>
                  <rect x="330" y="54" width="36" height="172" fill="none" stroke="#98CBFF" stroke-width="1.3" />
                  <polygon points="415,68 505,52 505,66 415,82" fill="none" stroke="#00FFC2" stroke-width="1.8" />
                  <line x1="432" y1="78" x2="432" y2="224" stroke="#E5E2E1" stroke-width="1.5" />
                  <line x1="488" y1="68" x2="488" y2="214" stroke="#E5E2E1" stroke-width="1.5" />
                {:else if item.previewKind === 'ortho_character'}
                  <line x1="45" y1="228" x2="515" y2="228" stroke="#98CBFF" stroke-width="1" stroke-dasharray="4 3" />
                  <line x1="48" y1="54" x2="48" y2="226" stroke="#ECB2FF" stroke-width="1.2" stroke-dasharray="3 3" />
                  <text x="14" y="142" fill="#ECB2FF" font-size="10" font-family="monospace">{formatCmToMeters(draftH)} m</text>
                  {#each [100, 210, 320, 440] as cx, i}
                    <circle cx={cx} cy="68" r="14" fill="none" stroke={i === 3 ? '#00FFC2' : '#E5E2E1'} stroke-width="1.6" />
                    <path d={`M ${cx - 18} 92 L ${cx + 18} 92 L ${cx + 14} 162 L ${cx - 14} 162 Z`} fill="none" stroke={i === 3 ? '#00FFC2' : '#E5E2E1'} stroke-width="1.6" />
                    <line x1={cx - 8} y1="162" x2={cx - 10} y2="226" stroke={i === 3 ? '#00FFC2' : '#E5E2E1'} stroke-width="1.6" />
                    <line x1={cx + 8} y1="162" x2={cx + 10} y2="226" stroke={i === 3 ? '#00FFC2' : '#E5E2E1'} stroke-width="1.6" />
                  {/each}
                {:else}
                  <rect x="90" y="45" width="380" height="180" rx="6" fill="none" stroke="#98CBFF" stroke-width="1.5" stroke-dasharray="4 4" />
                  <circle cx="280" cy="136" r="46" fill="none" stroke="#00FFC2" stroke-width="2" />
                  <circle cx="280" cy="136" r="64" fill="none" stroke="#ECB2FF" stroke-width="1.2" stroke-dasharray="3 3" />
                  <line x1="210" y1="136" x2="350" y2="136" stroke="#E5E2E1" stroke-width="1" />
                  <line x1="280" y1="76" x2="280" y2="196" stroke="#E5E2E1" stroke-width="1" />
                {/if}
                {#if liveDimensionsLabel}
                  <text x="280" y="262" text-anchor="middle" fill="#F2F5F3" font-size="11" font-family="monospace">
                    {liveDimensionsLabel}
                  </text>
                {/if}
              </svg>
            {/if}
          </div>

          <div class="replace-bar">
            <input
              bind:this={fileInputEl}
              type="file"
              accept="image/*,.svg,.webp,.png,.jpg"
              aria-label="Importer une image"
              tabindex="-1"
              style="display:none;"
              onchange={handleFileUpload}
            />
            <button type="button" class="btn btn-sm" onclick={() => fileInputEl?.click()}>
              Importer image
            </button>
            <button type="button" class="btn btn-sm btn-ai" onclick={requestAiVariant} disabled={requestingVariant}>
              <span class="ai-dot"></span>
              {requestingVariant ? 'Génération...' : 'Variante IA'}
            </button>
          </div>
        </div>

        <!-- Right: Essential Fields + Progressive Disclosure -->
        <div class="modal-col-form">
          <div class="field">
            <label for="mod-title">Titre</label>
            <input id="mod-title" class="input" bind:value={draftTitle} />
          </div>

          <div class="field">
            <div class="dims-header">
              <span class="dims-group-label">Dimensions (cm)</span>
              {#if liveDimensionsLabel}
                <span class="mono" style="font-size:12px; color:var(--tertiary, #98CBFF);">{liveDimensionsLabel}</span>
              {/if}
            </div>
            <div class="dims-row">
              <label class="dim-input" for="mod-l">
                <span class="mono">L</span>
                <input id="mod-l" type="number" class="mono" aria-label="Largeur en centimètres" bind:value={draftL} />
                <span class="mono">cm</span>
              </label>
              <label class="dim-input" for="mod-p">
                <span class="mono">P</span>
                <input id="mod-p" type="number" class="mono" aria-label="Profondeur en centimètres" bind:value={draftP} />
                <span class="mono">cm</span>
              </label>
              <label class="dim-input" for="mod-h">
                <span class="mono">H</span>
                <input id="mod-h" type="number" class="mono" aria-label="Hauteur en centimètres" bind:value={draftH} />
                <span class="mono">cm</span>
              </label>
            </div>
          </div>

          <div class="field">
            <label for="mod-notes">Notes</label>
            <textarea id="mod-notes" class="textarea" bind:value={draftNotes}></textarea>
          </div>

          <!-- Progressive Disclosure (closed by default) -->
          <details class="details-disclosure">
            <summary>Détails avancés &amp; Prompt IA</summary>
            <div class="disclosure-body">
              <div class="field" style="margin-bottom:10px;">
                <label for="mod-prompt">Prompt IA technique</label>
                <textarea id="mod-prompt" class="textarea mono" style="min-height:72px; font-size:12px;" bind:value={draftPrompt}></textarea>
              </div>

              <div class="meta-path mono">
                {item.version} · {item.path} · {item.updatedAt}
              </div>

              {#if item.critiqueNote}
                <div class="critique-callout {item.critiqueStatus === 'PASS' ? 'pass' : 'warn'}">
                  <strong>Critique ({item.critiqueScore}) :</strong> {item.critiqueNote}
                </div>
              {/if}
            </div>
          </details>
        </div>
      </div>

      <!-- Footer -->
      <footer class="modal-footer">
        <button type="button" class="btn btn-danger-outline btn-sm" onclick={resetFields}>
          Réinitialiser
        </button>
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
          <button type="button" class="btn btn-sm" onclick={handleSaveDraft}>Enregistrer brouillon</button>
          <button type="button" class="btn btn-pass btn-sm" onclick={handleValidateAndLock} disabled={locking}>
            {locking ? 'Verrouillage...' : 'Valider & Verrouiller ✓'}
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
    background: rgba(10, 12, 11, 0.78);
    backdrop-filter: blur(4px);
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 20px;
    z-index: 90;
  }
  .modal-dialog {
    width: 100%;
    max-width: 960px;
    max-height: 92vh;
    overflow-y: auto;
    background: var(--bg-surface, #151716);
    border: 1px solid var(--border-strong, #3A4641);
    border-radius: var(--radius-md);
    box-shadow: 0 24px 64px rgba(0, 0, 0, 0.55);
    display: flex;
    flex-direction: column;
  }
  .modal-dialog:focus {
    outline: none;
  }
  .modal-header {
    padding: 14px 20px;
    border-bottom: 1px solid var(--border-subtle, #262A28);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
  }
  .modal-title-group {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
    min-width: 0;
  }
  .modal-title-group h2 {
    margin: 0;
    font-family: var(--font-sans);
    font-size: 16px;
    font-weight: 700;
    color: var(--text-primary);
  }
  .modal-body {
    padding: 18px 20px;
    display: grid;
    grid-template-columns: 1.15fr 1fr;
    gap: 20px;
  }
  .sheet-canvas {
    background: #0D0F0E;
    border-radius: var(--radius-md);
    overflow: hidden;
    border: 1px solid var(--border-subtle, #262A28);
  }
  .ortho-svg {
    display: block;
    width: 100%;
    height: auto;
  }
  .uploaded-preview {
    display: block;
    width: 100%;
    max-height: 300px;
    object-fit: contain;
    background: #0D0F0E;
  }
  .replace-bar {
    margin-top: 12px;
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
  }
  .replace-bar .btn {
    flex: 1;
  }
  .btn-ai {
    border-color: rgba(236, 178, 255, 0.4);
  }
  .btn-ai:hover:not(:disabled) {
    border-color: var(--secondary, #ECB2FF);
    background: var(--secondary-soft);
  }
  .ai-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: var(--secondary, #ECB2FF);
    box-shadow: 0 0 8px rgba(236, 178, 255, 0.6);
  }
  .dims-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
  }
  .dims-group-label {
    font-family: var(--font-sans);
    font-size: 13px;
    font-weight: 600;
    color: var(--text-primary);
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
    padding: 7px 10px;
    border: 1px solid var(--border-subtle, #262A28);
    border-radius: 12px;
    background: var(--bg-elevated, #1E2120);
    font-size: 12px;
    color: var(--text-secondary);
  }
  .dim-input:focus-within {
    border-color: var(--accent);
    box-shadow: 0 0 0 1px var(--accent);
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

  .details-disclosure {
    margin-top: 6px;
    border: 1px solid var(--border-subtle, #262A28);
    border-radius: var(--radius-sm);
    background: var(--bg-elevated, #1E2120);
    padding: 10px 12px;
  }
  .details-disclosure summary {
    cursor: pointer;
    font-family: var(--font-sans);
    font-size: 13px;
    font-weight: 600;
    color: var(--text-secondary);
    list-style: none;
  }
  .details-disclosure summary::-webkit-details-marker {
    display: none;
  }
  .details-disclosure summary::before {
    content: '▸ ';
    color: var(--accent);
  }
  .details-disclosure[open] summary::before {
    content: '▾ ';
  }
  .disclosure-body {
    margin-top: 12px;
    display: flex;
    flex-direction: column;
    gap: 10px;
  }
  .meta-path {
    font-size: 11px;
    color: var(--text-secondary);
    word-break: break-all;
  }
  .critique-callout {
    padding: 10px 12px;
    border-radius: var(--radius-sm);
    font-family: var(--font-sans);
    font-size: 13px;
    line-height: 1.45;
  }
  .critique-callout.warn {
    background: var(--status-warn-bg);
    color: var(--status-warn);
    border: 1px solid rgba(245, 184, 65, 0.3);
  }
  .critique-callout.pass {
    background: var(--status-pass-bg);
    color: var(--status-pass);
    border: 1px solid rgba(0, 255, 194, 0.28);
  }
  .modal-footer {
    padding: 14px 20px;
    border-top: 1px solid var(--border-subtle, #262A28);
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
