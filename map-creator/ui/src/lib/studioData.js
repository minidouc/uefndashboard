// Studio UEFN — Phase metadata, guided tutorials, and deliverable definitions

export const STUDIO_STAGES = [
  { id: 'sur_papier', number: '01', title: 'Sur papier' },
  { id: 'en_gris', number: '02', title: 'En gris (3 ⇄ 4)' },
  { id: 'en_vrai', number: '03', title: 'En vrai' }
];

export const PHASE_GUIDES = {
  '0': {
    code: '0',
    shortLabel: 'Brief',
    stage: 'sur_papier',
    gateId: 'brief',
    aiPrepared: 'Cadrage initial du concept, verbe principal et premières hypothèses de périmètre (IN / OUT).',
    expectedFromYou: 'Valide la promesse de jeu, tranche les points flous et verrouille le périmètre avant de bâtir l\'univers.'
  },
  '1': {
    code: '1',
    shortLabel: 'Univers',
    stage: 'sur_papier',
    gateId: 'brief',
    aiPrepared: 'Bible d\'univers, bible visuelle, guide de direction artistique (bloc de style + bloc d\'interdits) et palette.',
    expectedFromYou: 'Vérifie la cohérence artistique et verrouille les règles visuelles qui guideront toutes les images.'
  },
  '2A': {
    code: '2A',
    shortLabel: 'Plan 2D',
    stage: 'sur_papier',
    gateId: 'texte',
    aiPrepared: 'Plans 2D architecturaux sur 4 couches (a·Scène, b·Fonds, c·Détails, d·Effets) + coupe A–A\' et contrôle géométrique.',
    expectedFromYou: 'Inspecte les couches, les passages libres (≥ 180 uu) et la raison d\'auteur de chaque élément avant de verrouiller.'
  },
  '2B': {
    code: '2B',
    shortLabel: 'Gameplay',
    stage: 'sur_papier',
    gateId: 'conception',
    aiPrepared: 'Verbe principal, boucle de jeu, câblage des appareils UEFN/Verse et planches d\'intention (keyshots).',
    expectedFromYou: 'Confirme la faisabilité catalogue UEFN/Verse et autorise le passage en graybox.'
  },
  '3': {
    code: '3',
    shortLabel: 'Graybox',
    stage: 'en_gris',
    gateId: 'ecriture_uefn',
    aiPrepared: 'Lots Outbox prêts à poser la géométrie grise dans UEFN (couches a·Scène et b·Fonds) avec relecture éditeur.',
    expectedFromYou: 'Autorise l\'écriture UEFN, vérifie la pose par lots dans le Capot technique et teste les proportions.'
  },
  '4': {
    code: '4',
    shortLabel: 'Corrections',
    stage: 'en_gris',
    gateId: 'gameplay',
    aiPrepared: 'Synthèse des retours playtest traduits en corrections de plan, hauteurs de marches et réglages gameplay.',
    expectedFromYou: 'Valide le verrou gameplay dès que la boucle est fluide en graybox avant de lancer la production finale.'
  },
  '2B+': {
    code: '2B+',
    shortLabel: 'Feuilles de design',
    stage: 'en_vrai',
    gateId: 'planches',
    aiPrepared: '4 planches orthographiques (4 vues + cotes cm + nuancier) générées par le Concepteur d\'images et évaluées par le Critique.',
    expectedFromYou: 'Vérifie les proportions, la palette et la cohérence DA. Tu peux modifier, remplacer ou verrouiller chaque planche.'
  },
  '5': {
    code: '5',
    shortLabel: 'Assets',
    stage: 'en_vrai',
    gateId: null,
    aiPrepared: 'Sélection catalogue Fortnite/Fab (90 %) + maillages héros 3D calibrés sur les feuilles de design verrouillées.',
    expectedFromYou: 'Contrôle le budget mémoire et l\'échelle réelle des modèles avant l\'assemblage final.'
  },
  '6': {
    code: '6',
    shortLabel: 'Vérification',
    stage: 'en_vrai',
    gateId: 'verification',
    aiPrepared: 'Audit automatisé sur les 16 critères qualité, collisions, flottants et budget mémoire par quartier.',
    expectedFromYou: 'Passe en revue les éventuelles alertes et signe la validation 16 critères.'
  },
  '7': {
    code: '7',
    shortLabel: 'Audio & UI',
    stage: 'en_vrai',
    gateId: null,
    aiPrepared: 'Intégration des écrans HUD, feedbacks de game feel, ambiances sonores par zone et éclairage final (couche d).',
    expectedFromYou: 'Vérifie la lisibilité du HUD en jeu et l\'équilibre sonore.'
  },
  '8': {
    code: '8',
    shortLabel: 'Optimisation',
    stage: 'en_vrai',
    gateId: null,
    aiPrepared: 'Profiling mémoire, HLOD, streaming des quartiers et passe finale des validateurs protégés.',
    expectedFromYou: 'Confirme la marge mémoire (< 85 000 uu) et la fluidité cible.'
  },
  '9': {
    code: '9',
    shortLabel: 'Publication',
    stage: 'en_vrai',
    gateId: 'publication',
    aiPrepared: 'Dossier de publication UEFN complet, preuves brutes archivées et checklist de mise en ligne.',
    expectedFromYou: 'Donne le feu vert final humain pour publier l\'île.'
  }
};

export const FALLBACK_PHASES = [
  { id: '0_IDEATION', code: '0', label: 'Idéation & Cadrage', stage: 'sur_papier', required_gates: [] },
  { id: '1_BRIEF', code: '1', label: 'Brief & Univers', stage: 'sur_papier', required_gates: ['brief'] },
  { id: '2A_PLANS', code: '2A', label: 'Plans 2D (4 couches)', stage: 'sur_papier', required_gates: ['salle_grise', 'texte'] },
  { id: '2B_CONCEPT', code: '2B', label: 'Gameplay & Conception', stage: 'sur_papier', required_gates: ['conception'] },
  { id: '3_GRAYBOX', code: '3', label: 'Graybox UEFN', stage: 'en_gris', required_gates: ['ecriture_uefn'] },
  { id: '4_PLAYTEST', code: '4', label: 'Playtest & Corrections', stage: 'en_gris', required_gates: ['gameplay'] },
  { id: '2B_PLUS_SHEETS', code: '2B+', label: 'Feuilles de design', stage: 'en_vrai', required_gates: ['planches'] },
  { id: '5_ASSETS', code: '5', label: 'Assets & Habillage', stage: 'en_vrai', required_gates: [] },
  { id: '6_VERIFY', code: '6', label: 'Vérification 16 critères', stage: 'en_vrai', required_gates: ['verification'] },
  { id: '7_POLISH', code: '7', label: 'Audio, HUD & Effets', stage: 'en_vrai', required_gates: [] },
  { id: '8_OPTIM', code: '8', label: 'Optimisation & HLOD', stage: 'en_vrai', required_gates: [] },
  { id: '9_PUBLISH', code: '9', label: 'Publication UEFN', stage: 'en_vrai', required_gates: ['publication'] }
];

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
    aiPrepared: `Livrables générés par l'équipe d'agents pour l'étape ${phase.label || phase.id}.`,
    expectedFromYou: 'Relis, ajuste ou remplace les éléments produits par l\'IA avant de valider cette étape.'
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
      subtitle: 'Promesse, verbe principal et frontières IN / OUT',
      path: 'deliverables/brief.json',
      version: 'v1',
      updatedAt: '2026-11-26',
      status: 'locked',
      critiqueStatus: 'PASS',
      critiqueScore: '96/100',
      critiqueNote: 'Périmètre clair, zéro contradiction, faisable en 16×16 tuiles UEFN.',
      dimensions: { l: 8192, p: 8192, h: 768 },
      swatches: ['#C84B28', '#F5F3EE', '#17191C', '#1D7F54'],
      notes: 'Verbe principal : Grappiner & Glisser sur les toits de l\'Esplanade. 90 % assets catalogue + 1 monolithe héros.',
      prompt: 'Rédiger le brief structuré (pitch, core_promise, scope_in, scope_out) sans mot vague.',
      previewKind: 'text',
      customImageUrl: null
    },
    {
      id: 'deliv_da_01',
      phaseCode: '1',
      galleryType: 'textes',
      sheetCategory: null,
      title: 'Guide de Direction Artistique — Neo-Kyoto',
      subtitle: 'Bloc de style, palette papier/vermillon & bloc d\'interdits',
      path: 'deliverables/art_direction.md',
      version: 'v2',
      updatedAt: '2026-11-26',
      status: 'locked',
      critiqueStatus: 'PASS',
      critiqueScore: '95/100',
      critiqueNote: 'Palette cohérente : béton brut chaud, laque terre cuite, lanternes papier.',
      dimensions: { l: 0, p: 0, h: 0 },
      swatches: ['#C84B28', '#E07A5F', '#3D405B', '#81B29A', '#F5F3EE'],
      notes: 'Interdits stricts : aucun néon violet/cyan saturé, aucune surface miroir bruyante.',
      prompt: 'Style architectural néo-japonais brutaliste et chaleureux sous ciel couvert après pluie.',
      previewKind: 'palette',
      customImageUrl: null
    },
    {
      id: 'deliv_plan_plaza',
      phaseCode: '2A',
      galleryType: 'plans',
      sheetCategory: null,
      title: 'Plan 2D 4 couches — district_plaza',
      subtitle: 'Esplanade Principale · 16×16 tuiles · 2 niveaux + rampe',
      path: 'plans/district_plaza.json',
      version: 'v2',
      updatedAt: '2026-11-26',
      status: 'locked',
      critiqueStatus: 'PASS',
      critiqueScore: '100/100',
      critiqueNote: '0 collision, 0 flottant, passages libres ≥ 180 uu vérifiés par script.',
      dimensions: { l: 8192, p: 8192, h: 768 },
      swatches: ['#1E6091', '#6C757D', '#D97706', '#0F766E'],
      notes: 'Raison d\'auteur renseignée sur 100 % des éléments. Coupe A–A\' calibrée à 384 uu par étage.',
      prompt: 'Plan 4 couches (a·Scène, b·Fonds, c·Détails, d·Effets) sur grille 512 uu.',
      previewKind: 'plan',
      customImageUrl: null
    },
    {
      id: 'deliv_verse_grapple',
      phaseCode: '2B',
      galleryType: 'textes',
      sheetCategory: null,
      title: 'Spécification Gameplay & Module Verse',
      subtitle: 'Mécanique Grappin + Activation de balise en rythme',
      path: 'deliverables/gameplay_verse.md',
      version: 'v1',
      updatedAt: '2026-11-26',
      status: 'locked',
      critiqueStatus: 'PASS',
      critiqueScore: '93/100',
      critiqueNote: 'Testé 10 min en salle grise : flux vertical fluide et lisible.',
      dimensions: { l: 0, p: 0, h: 0 },
      swatches: ['#1D7F54', '#17191C', '#C84B28'],
      notes: 'Appareils UEFN standards + script Verse léger réutilisant le timer de la bibliothèque.',
      prompt: 'Câbler la boucle d\'activation de balise avec retour visuel et sonore immédiat.',
      previewKind: 'code',
      customImageUrl: null
    },
    {
      id: 'sheet_kaito',
      phaseCode: '2B+',
      galleryType: 'feuilles',
      sheetCategory: 'personnages',
      title: 'Kaito — Gardien de l\'Esplanade',
      subtitle: 'Planche orthographique 4 vues · 182 cm',
      path: 'deliverables/sheets/kaito_guard.json',
      version: 'v2',
      updatedAt: '2026-11-30',
      status: 'locked',
      critiqueStatus: 'PASS',
      critiqueScore: '94/100',
      critiqueNote: 'Silhouette immédiatement lisible à 40 m, proportions conformes au rig Fortnite.',
      dimensions: { l: 64, p: 42, h: 182 },
      swatches: ['#C84B28', '#17191C', '#E07A5F', '#3D405B', '#81B29A'],
      notes: 'Manteau court coupe architecturale pour ne pas gêner les animations de glissade et de grappin.',
      prompt: 'Orthographic 4-view turnaround sheet (front, side, back, 3/4) of Kaito urban guardian, matte terracotta coat, dark slate harness, drafting paper.',
      previewKind: 'ortho_character',
      customImageUrl: null
    },
    {
      id: 'sheet_torii',
      phaseCode: '2B+',
      galleryType: 'feuilles',
      sheetCategory: 'objets_heros',
      title: 'Torii Mécanique — Portail Principal',
      subtitle: 'Planche 4 vues + cotes · 640 × 512 cm',
      path: 'deliverables/sheets/torii_gate_north.json',
      version: 'v1',
      updatedAt: '2026-11-30',
      status: 'review',
      critiqueStatus: 'WARN',
      critiqueScore: 'À VÉRIFIER',
      critiqueNote: 'Augmenter le contraste entre la laque vermillon et la pierre sombre sous pluie.',
      dimensions: { l: 512, p: 160, h: 640 },
      swatches: ['#C84B28', '#2B2D42', '#D90429', '#8D99AE', '#EDF2F4'],
      notes: 'Passage libre central min. 220 cm pour glissade. Point d\'ancrage grappin sous la traverse haute.',
      prompt: 'Monumental mechanical Torii gate, Neo-Kyoto esplanade, vermilion lacquer pillars with weathered brass hydraulic pistons, dark basalt plinths, overcast rain lighting.',
      previewKind: 'ortho_torii',
      customImageUrl: null
    },
    {
      id: 'sheet_lantern',
      phaseCode: '2B+',
      galleryType: 'feuilles',
      sheetCategory: 'objets_heros',
      title: 'Lanterne Suspendue — Borne de Grappin',
      subtitle: 'Planche technique · 120 × 90 cm · Pivot calibré',
      path: 'deliverables/sheets/grapple_lantern.json',
      version: 'v3',
      updatedAt: '2026-11-30',
      status: 'validated',
      critiqueStatus: 'PASS',
      critiqueScore: '97/100',
      critiqueNote: 'Point d\'ancrage grappin parfaitement identifiable sans surcharger la scène.',
      dimensions: { l: 90, p: 90, h: 120 },
      swatches: ['#F4A261', '#E76F51', '#264653', '#2A9D8F', '#1A1A24'],
      notes: 'Rayon de détection grappin R = 45 cm sur l\'anneau inférieur. Émission chaude modérée.',
      prompt: 'Suspended paper-and-brass architectural lantern with visible mechanical grapple ring underneath, 4-view orthographic blueprint.',
      previewKind: 'ortho_lantern',
      customImageUrl: null
    },
    {
      id: 'sheet_hud',
      phaseCode: '2B+',
      galleryType: 'feuilles',
      sheetCategory: 'interface_hud',
      title: 'HUD Boussole & Jauge de Grappin',
      subtitle: 'Wireframe 16:9 · 1920×1080 · Safe Zone 90 %',
      path: 'deliverables/sheets/hud_compass.json',
      version: 'v1',
      updatedAt: '2026-11-30',
      status: 'validated',
      critiqueStatus: 'PASS',
      critiqueScore: '91/100',
      critiqueNote: 'Conforme aux guidelines Epic : faible encombrement et contraste élevé.',
      dimensions: { l: 1920, p: 0, h: 1080 },
      swatches: ['#FFFFFF', '#C84B28', '#5B6068', '#1D7F54', '#17191C'],
      notes: 'Affichage minimaliste : boussole haute, réticule d\'accroche grappin et compteur 3 charges.',
      prompt: 'Minimalist architectural game HUD wireframe 16:9, subtle top compass, grapple charge indicator bottom right, high legibility.',
      previewKind: 'ortho_hud',
      customImageUrl: null
    },
    {
      id: 'deliv_graybox_01',
      phaseCode: '3',
      galleryType: 'plans',
      sheetCategory: null,
      title: 'Lot 01 — Graybox Esplanade (Couches a + b)',
      subtitle: '18 acteurs posés & relus dans UEFN',
      path: 'outbox/validated/lot_01_graybox.json',
      version: 'v1',
      updatedAt: '2026-11-26',
      status: 'validated',
      critiqueStatus: 'PASS',
      critiqueScore: 'VALIDÉ',
      critiqueNote: 'Preuve brute enregistrée dans outbox/responses/ et validée par relecture.',
      dimensions: { l: 8192, p: 8192, h: 768 },
      swatches: ['#1E6091', '#6C757D', '#1D7F54'],
      notes: 'Plateforme principale, rampe nord et murs d\'horizon posés à la grille 512 uu.',
      prompt: 'Découper le plan validé en lots Outbox vérifiés.',
      previewKind: 'plan',
      customImageUrl: null
    },
    {
      id: 'deliv_playtest_01',
      phaseCode: '4',
      galleryType: 'textes',
      sheetCategory: null,
      title: 'Rapport Playtest & Corrections Graybox',
      subtitle: 'Temps de parcours, lignes de vue & ajustements rampe',
      path: 'deliverables/playtest_notes.md',
      version: 'v1',
      updatedAt: '2026-11-26',
      status: 'draft',
      critiqueStatus: 'WARN',
      critiqueScore: 'EN COURS',
      critiqueNote: 'Attente de signature humaine du verrou gameplay après essai sur UEFN.',
      dimensions: { l: 0, p: 0, h: 0 },
      swatches: ['#B77213', '#17191C'],
      notes: 'Élargir le palier haut de 1 tuile pour fluidifier la sortie de glissade.',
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
