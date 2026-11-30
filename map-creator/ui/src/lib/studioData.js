// Studio UEFN — Métadonnées des phases, guides pédagogiques, formatage métrique/uu et livrables par défaut

export const STUDIO_STAGES = [
  { id: 'sur_papier', number: '01', title: 'Sur papier' },
  { id: 'en_gris', number: '02', title: 'En boîte grise (3 ⇄ 4)' },
  { id: 'en_vrai', number: '03', title: 'Production finale' }
];

export const PHASE_GUIDES = {
  '0': {
    code: '0',
    shortLabel: 'Idée & Cadre',
    stage: 'sur_papier',
    gateId: 'brief',
    aiPrepared: 'L\'IA a posé l\'idée centrale et le périmètre de votre île.',
    expectedFromYou: 'Relisez la promesse de jeu et validez le cadre initial.'
  },
  '1': {
    code: '1',
    shortLabel: 'Univers & Style',
    stage: 'sur_papier',
    gateId: 'brief',
    aiPrepared: 'L\'IA a défini l\'ambiance visuelle, les couleurs et les interdits.',
    expectedFromYou: 'Validez l\'atmosphère et les couleurs avant de dessiner le niveau.'
  },
  '2A': {
    code: '2A',
    shortLabel: 'Plan 2D',
    stage: 'sur_papier',
    gateId: 'texte',
    aiPrepared: 'L\'IA a tracé le plan 2D sur quatre calques calibrés.',
    expectedFromYou: 'Vérifiez le plan et la largeur des passages avant validation.'
  },
  '2B': {
    code: '2B',
    shortLabel: 'Règles de jeu',
    stage: 'sur_papier',
    gateId: 'conception',
    aiPrepared: 'L\'IA a rédigé la boucle de jeu et les appareils UEFN.',
    expectedFromYou: 'Confirmez que les règles sont amusantes et faisables dans UEFN.'
  },
  '3': {
    code: '3',
    shortLabel: 'Boîte grise',
    stage: 'en_gris',
    gateId: 'ecriture_uefn',
    aiPrepared: 'L\'IA a découpé le plan en lots de boîte grise.',
    expectedFromYou: 'Envoyez les lots vers UEFN puis testez les volumes.'
  },
  '4': {
    code: '4',
    shortLabel: 'Tests & Ajustements',
    stage: 'en_gris',
    gateId: 'gameplay',
    aiPrepared: 'L\'IA a regroupé vos retours de test en réglages concrets.',
    expectedFromYou: 'Testez les déplacements en boucle puis validez le gameplay.'
  },
  '2B+': {
    code: '2B+',
    shortLabel: 'Planches 3D',
    stage: 'en_vrai',
    gateId: 'planches',
    aiPrepared: 'L\'IA a préparé quatre planches 3D avec mesures et couleurs.',
    expectedFromYou: 'Contrôlez les proportions et le style de chaque élément.'
  },
  '5': {
    code: '5',
    shortLabel: 'Décors & Assets',
    stage: 'en_vrai',
    gateId: null,
    aiPrepared: 'L\'IA a choisi les assets catalogue et préparé les modèles.',
    expectedFromYou: 'Vérifiez l\'échelle des objets et la marge mémoire disponible.'
  },
  '6': {
    code: '6',
    shortLabel: 'Contrôle qualité',
    stage: 'en_vrai',
    gateId: 'verification',
    aiPrepared: 'L\'IA a exécuté les seize contrôles automatiques sur votre île.',
    expectedFromYou: 'Consultez les alertes restantes et signez le contrôle qualité.'
  },
  '7': {
    code: '7',
    shortLabel: 'Son, UI & Lumières',
    stage: 'en_vrai',
    gateId: null,
    aiPrepared: 'L\'IA a réglé l\'interface joueur, les sons et l\'éclairage final.',
    expectedFromYou: 'Vérifiez la lisibilité du HUD et l\'équilibre sonore en jeu.'
  },
  '8': {
    code: '8',
    shortLabel: 'Optimisation',
    stage: 'en_vrai',
    gateId: null,
    aiPrepared: 'L\'IA a contrôlé la mémoire par quartier et les niveaux HLOD.',
    expectedFromYou: 'Confirmez que le budget mémoire reste fluide partout.'
  },
  '9': {
    code: '9',
    shortLabel: 'Publication',
    stage: 'en_vrai',
    gateId: 'publication',
    aiPrepared: 'L\'IA a réuni les preuves de test et le dossier final.',
    expectedFromYou: 'Donnez votre feu vert final pour publier l\'île Fortnite.'
  }
};

export const FALLBACK_PHASES = [
  { id: '0_IDEATION', code: '0', label: 'Idée & Cadre', stage: 'sur_papier', required_gates: [] },
  { id: '1_BRIEF', code: '1', label: 'Univers & Style', stage: 'sur_papier', required_gates: ['brief'] },
  { id: '2A_PLANS', code: '2A', label: 'Plans 2D (4 calques)', stage: 'sur_papier', required_gates: ['salle_grise', 'texte'] },
  { id: '2B_CONCEPT', code: '2B', label: 'Règles de jeu & Appareils', stage: 'sur_papier', required_gates: ['conception'] },
  { id: '3_GRAYBOX', code: '3', label: 'Boîte grise UEFN', stage: 'en_gris', required_gates: ['ecriture_uefn'] },
  { id: '4_PLAYTEST', code: '4', label: 'Tests & Ajustements', stage: 'en_gris', required_gates: ['gameplay'] },
  { id: '2B_PLUS_SHEETS', code: '2B+', label: 'Planches 3D & Mesures', stage: 'en_vrai', required_gates: ['planches'] },
  { id: '5_ASSETS', code: '5', label: 'Décors & Assets', stage: 'en_vrai', required_gates: [] },
  { id: '6_VERIFY', code: '6', label: 'Contrôle qualité 16 points', stage: 'en_vrai', required_gates: ['verification'] },
  { id: '7_POLISH', code: '7', label: 'Son, UI & Lumières', stage: 'en_vrai', required_gates: [] },
  { id: '8_OPTIM', code: '8', label: 'Optimisation & Mémoire', stage: 'en_vrai', required_gates: [] },
  { id: '9_PUBLISH', code: '9', label: 'Publication Fortnite', stage: 'en_vrai', required_gates: ['publication'] }
];

export function formatCmToMeters(cm) {
  const n = Number(cm) || 0;
  return (n / 100).toLocaleString('fr-FR', {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2
  });
}

export function formatMetersCompact(dims, sheetCategory = null) {
  if (!dims) return '';
  const l = Number(dims.l) || 0;
  const p = Number(dims.p) || 0;
  const h = Number(dims.h) || 0;
  if (!l && !p && !h) return '';

  if (sheetCategory === 'interface_hud' || (p === 0 && l >= 1000 && h >= 500)) {
    return `${l} × ${h} px`;
  }

  if (sheetCategory === 'personnages' || (l > 0 && l < 100 && p > 0 && p < 100 && h >= 140)) {
    return `${formatCmToMeters(h)} m`;
  }

  const axes = [l, h].filter((v) => v > 0);
  if (axes.length === 0 && p > 0) {
    return `${formatCmToMeters(p)} m`;
  }
  if (axes.length === 1) {
    return `${formatCmToMeters(axes[0])} m`;
  }
  return `${axes.map((v) => formatCmToMeters(v)).join(' × ')} m`;
}

export function formatDimensionsDual(dimensions, sheetCategory = null, compact = false) {
  if (!dimensions) return '';
  const l = Number(dimensions.l) || 0;
  const p = Number(dimensions.p) || 0;
  const h = Number(dimensions.h) || 0;
  if (!l && !p && !h) return '';

  if (sheetCategory === 'interface_hud') {
    return `${l} × ${h} px · Safe Zone 90 %`;
  }

  const axes = compact
    ? [l, h].filter((v) => v > 0)
    : [l, p, h].filter((v) => v > 0);
  if (axes.length === 0) return '';

  const metersText = axes.map((v) => `${formatCmToMeters(v)} m`).join(' × ');
  const cmText = `${axes.join(' × ')} cm`;
  const uuText = `${axes.join(' × ')} uu`;

  return compact
    ? `${metersText} · ${cmText} (${uuText})`
    : `${metersText} · ${cmText} · ${uuText}`;
}

export function getPhaseGuide(phase) {
  if (!phase) return PHASE_GUIDES['0'];
  const code = String(phase.code || '').trim();
  if (PHASE_GUIDES[code]) return PHASE_GUIDES[code];
  const upper = String(phase.id || '').toUpperCase();
  if (upper.includes('2B_PLUS') || upper.includes('2B+')) return PHASE_GUIDES['2B+'];
  if (upper.includes('2A')) return PHASE_GUIDES['2A'];
  if (upper.includes('2B')) return PHASE_GUIDES['2B'];
  const digit = upper.match(/^([0-9])/);
  if (digit && PHASE_GUIDES[digit[1]]) return PHASE_GUIDES[digit[1]];
  return {
    code: code || phase.id,
    shortLabel: phase.label || phase.id,
    stage: phase.stage || 'sur_papier',
    gateId: phase.required_gates?.[0] || null,
    aiPrepared: 'L\'IA a préparé les livrables de cette étape.',
    expectedFromYou: 'Relisez et ajustez les éléments avant de valider l\'étape.'
  };
}

export function createDefaultDeliverables() {
  return [
    {
      id: 'deliv_brief_01',
      phaseCode: '0',
      galleryType: 'textes',
      sheetCategory: null,
      title: 'Brief & Périmètre Vertical Slice',
      subtitle: 'Promesse, action clé et frontières IN / OUT',
      path: 'deliverables/brief.json',
      version: 'v1',
      updatedAt: '2026-11-26',
      status: 'locked',
      critiqueStatus: 'PASS',
      critiqueScore: '96/100',
      critiqueNote: 'Périmètre clair, zéro contradiction, réalisable sur une esplanade de 16×16 tuiles UEFN.',
      dimensions: { l: 8192, p: 8192, h: 768 },
      swatches: ['#00FFC2', '#151716', '#ECB2FF', '#98CBFF'],
      notes: 'Action principale : Grappiner & Glisser sur les toits de l\'Esplanade. 90 % d\'assets catalogue + 1 portail héros.',
      prompt: 'Rédiger le brief structuré (pitch, core_promise, scope_in, scope_out) sans terme vague.',
      previewKind: 'text',
      customImageUrl: null
    },
    {
      id: 'deliv_da_01',
      phaseCode: '1',
      galleryType: 'textes',
      sheetCategory: null,
      title: 'Guide de Direction Artistique — Neo-Kyoto',
      subtitle: 'Ambiance nocturne obsidienne, repères mint & matériaux',
      path: 'deliverables/art_direction.md',
      version: 'v2',
      updatedAt: '2026-11-26',
      status: 'locked',
      critiqueStatus: 'PASS',
      critiqueScore: '95/100',
      critiqueNote: 'Palette cohérente : basalte sombre mat, balises menthe électrique et verre dépoli.',
      dimensions: { l: 0, p: 0, h: 0 },
      swatches: ['#0D0D0D', '#1E2120', '#00FFC2', '#ECB2FF', '#98CBFF'],
      notes: 'Règles visuelles strictes : surfaces sombres mates pour la lisibilité, accents lumineux réservés aux objectifs.',
      prompt: 'Style architectural néo-japonais brutaliste en obsidienne mate avec guidage lumineux sobre après la pluie.',
      previewKind: 'palette',
      customImageUrl: null
    },
    {
      id: 'deliv_plan_plaza',
      phaseCode: '2A',
      galleryType: 'plans',
      sheetCategory: null,
      title: 'Plan 2D 4 calques — district_plaza',
      subtitle: 'Esplanade Principale · 16×16 tuiles · 2 niveaux + rampe',
      path: 'plans/district_plaza.json',
      version: 'v2',
      updatedAt: '2026-11-26',
      status: 'locked',
      critiqueStatus: 'PASS',
      critiqueScore: '100/100',
      critiqueNote: '0 collision, 0 objet flottant, passages libres ≥ 1,80 m (180 uu) vérifiés automatiquement.',
      dimensions: { l: 8192, p: 8192, h: 768 },
      swatches: ['#00FFC2', '#83958C', '#ECB2FF', '#98CBFF'],
      notes: 'Intention renseignée sur 100 % des éléments. Hauteur d\'étage calibrée à 3,84 m (384 cm / 384 uu).',
      prompt: 'Plan 4 calques (a·Scène, b·Fonds, c·Détails, d·Effets) sur grille de 5,12 m (512 uu).',
      previewKind: 'plan',
      customImageUrl: null
    },
    {
      id: 'deliv_verse_grapple',
      phaseCode: '2B',
      galleryType: 'textes',
      sheetCategory: null,
      title: 'Règles de jeu & Module Verse',
      subtitle: 'Mécanique Grappin + Activation de balises en rythme',
      path: 'deliverables/gameplay_verse.md',
      version: 'v1',
      updatedAt: '2026-11-26',
      status: 'locked',
      critiqueStatus: 'PASS',
      critiqueScore: '93/100',
      critiqueNote: 'Testé 10 min en boîte grise : enchaînement vertical fluide et lisible.',
      dimensions: { l: 0, p: 0, h: 0 },
      swatches: ['#00FFC2', '#151716', '#ECB2FF'],
      notes: 'Appareils UEFN standards + script Verse léger réutilisant le chronomètre de la bibliothèque.',
      prompt: 'Relier l\'activation de balise avec retour visuel et sonore immédiat.',
      previewKind: 'code',
      customImageUrl: null
    },
    {
      id: 'sheet_kaito',
      phaseCode: '2B+',
      galleryType: 'feuilles',
      sheetCategory: 'personnages',
      title: 'Kaito — Gardien de l\'Esplanade',
      subtitle: 'Planche 4 vues (face, profil, dos, 3/4) · 1,82 m',
      path: 'deliverables/sheets/kaito_guard.json',
      version: 'v2',
      updatedAt: '2026-11-30',
      status: 'locked',
      critiqueStatus: 'PASS',
      critiqueScore: '94/100',
      critiqueNote: 'Silhouette immédiatement lisible à 40 m, proportions conformes au squelette Fortnite.',
      dimensions: { l: 64, p: 42, h: 182 },
      swatches: ['#00FFC2', '#1E2120', '#ECB2FF', '#98CBFF', '#E5E2E1'],
      notes: 'Veste courte structurée pour ne jamais gêner les animations de glissade et de grappin.',
      prompt: 'Orthographic 4-view turnaround sheet (front, side, back, 3/4) of Kaito urban guardian, matte obsidian coat, mint tactical trim, technical blueprint.',
      previewKind: 'ortho_character',
      customImageUrl: null
    },
    {
      id: 'sheet_torii',
      phaseCode: '2B+',
      galleryType: 'feuilles',
      sheetCategory: 'objets_heros',
      title: 'Torii Mécanique — Portail Principal',
      subtitle: 'Planche 4 vues + mesures · 5,12 × 6,40 m',
      path: 'deliverables/sheets/torii_gate_north.json',
      version: 'v1',
      updatedAt: '2026-11-30',
      status: 'review',
      critiqueStatus: 'WARN',
      critiqueScore: 'À VÉRIFIER',
      critiqueNote: 'Renforcer le contraste entre la traverse lumineuse et les piliers en basalte sombre sous pluie.',
      dimensions: { l: 512, p: 160, h: 640 },
      swatches: ['#00FFC2', '#262A28', '#ECB2FF', '#98CBFF', '#E5E2E1'],
      notes: 'Passage libre central min. 2,20 m (220 cm / 220 uu) pour glissade. Point d\'ancrage grappin sous la traverse haute.',
      prompt: 'Monumental mechanical Torii gate, Neo-Kyoto esplanade, matte dark basalt pillars with subtle mint telemetry inlays, overcast rain lighting.',
      previewKind: 'ortho_torii',
      customImageUrl: null
    },
    {
      id: 'sheet_lantern',
      phaseCode: '2B+',
      galleryType: 'feuilles',
      sheetCategory: 'objets_heros',
      title: 'Lanterne Suspendue — Borne de Grappin',
      subtitle: 'Planche technique · 0,90 × 1,20 m · Point d\'accroche calibré',
      path: 'deliverables/sheets/grapple_lantern.json',
      version: 'v3',
      updatedAt: '2026-11-30',
      status: 'validated',
      critiqueStatus: 'PASS',
      critiqueScore: '97/100',
      critiqueNote: 'Point d\'accroche grappin parfaitement identifiable sans surcharger l\'image.',
      dimensions: { l: 90, p: 90, h: 120 },
      swatches: ['#00FFC2', '#F5B841', '#1E2120', '#98CBFF', '#E5E2E1'],
      notes: 'Rayon de détection grappin R = 0,45 m (45 cm / 45 uu) sur l\'anneau inférieur. Halo doux.',
      prompt: 'Suspended architectural lantern with visible mechanical grapple ring underneath, 4-view orthographic blueprint.',
      previewKind: 'ortho_lantern',
      customImageUrl: null
    },
    {
      id: 'sheet_hud',
      phaseCode: '2B+',
      galleryType: 'feuilles',
      sheetCategory: 'interface_hud',
      title: 'HUD Boussole & Jauge de Grappin',
      subtitle: 'Maquette 16:9 · 1920×1080 px · Zone sûre 90 %',
      path: 'deliverables/sheets/hud_compass.json',
      version: 'v1',
      updatedAt: '2026-11-30',
      status: 'validated',
      critiqueStatus: 'PASS',
      critiqueScore: '91/100',
      critiqueNote: 'Conforme aux recommandations Epic : affichage discret et contraste élevé.',
      dimensions: { l: 1920, p: 0, h: 1080 },
      swatches: ['#F2F5F3', '#00FFC2', '#83958C', '#ECB2FF', '#151716'],
      notes: 'Affichage minimaliste : boussole en haut, viseur d\'accroche au centre et compteur 3 charges en bas à droite.',
      prompt: 'Minimalist architectural game HUD wireframe 16:9, subtle top compass, grapple charge indicator bottom right, high legibility.',
      previewKind: 'ortho_hud',
      customImageUrl: null
    },
    {
      id: 'deliv_graybox_01',
      phaseCode: '3',
      galleryType: 'plans',
      sheetCategory: null,
      title: 'Lot 01 — Boîte grise Esplanade (Calques a + b)',
      subtitle: '18 blocs posés & relus dans UEFN',
      path: 'outbox/validated/lot_01_graybox.json',
      version: 'v1',
      updatedAt: '2026-11-26',
      status: 'validated',
      critiqueStatus: 'PASS',
      critiqueScore: 'VALIDÉ',
      critiqueNote: 'Preuve d\'envoi enregistrée dans outbox/responses/ et validée par relecture.',
      dimensions: { l: 8192, p: 8192, h: 768 },
      swatches: ['#00FFC2', '#83958C', '#98CBFF'],
      notes: 'Plateforme principale, rampe nord et murs d\'horizon alignés sur la grille de 5,12 m (512 uu).',
      prompt: 'Découper le plan validé en lots Outbox vérifiés.',
      previewKind: 'plan',
      customImageUrl: null
    },
    {
      id: 'deliv_playtest_01',
      phaseCode: '4',
      galleryType: 'textes',
      sheetCategory: null,
      title: 'Rapport de test & Ajustements boîte grise',
      subtitle: 'Temps de parcours, visibilité & largeur des paliers',
      path: 'deliverables/playtest_notes.md',
      version: 'v1',
      updatedAt: '2026-11-26',
      status: 'draft',
      critiqueStatus: 'WARN',
      critiqueScore: 'EN COURS',
      critiqueNote: 'En attente de votre validation gameplay après essai réel dans UEFN.',
      dimensions: { l: 0, p: 0, h: 0 },
      swatches: ['#F5B841', '#151716'],
      notes: 'Élargir le palier haut de 1 tuile (5,12 m / 512 uu) pour fluidifier la sortie de glissade.',
      prompt: 'Traduire chaque retour joueur en correction mesurable sur le plan 2D.',
      previewKind: 'text',
      customImageUrl: null
    }
  ];
}

export function loadStudioDeliverables(projectSlug) {
  const defaults = createDefaultDeliverables();
  if (typeof window === 'undefined') return defaults;
  try {
    const raw = window.localStorage.getItem(`mc_studio_deliverables_${projectSlug}`);
    if (!raw) return defaults;
    const parsed = JSON.parse(raw);
    if (Array.isArray(parsed) && parsed.length > 0) return parsed;
  } catch {
    // ignore storage errors
  }
  return defaults;
}

export function saveStudioDeliverables(projectSlug, list) {
  if (typeof window === 'undefined') return;
  try {
    window.localStorage.setItem(`mc_studio_deliverables_${projectSlug}`, JSON.stringify(list));
  } catch {
    // ignore quota errors
  }
}
