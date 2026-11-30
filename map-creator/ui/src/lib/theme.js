// Hydrates CSS custom properties live + provides curated presets (SYNAPSE Obsidian default)

export const THEME_PRESETS = {
  'synapse-obsidian': {
    label: 'SYNAPSE Obsidian (Mint #00FFC2 — Défaut)',
    vars: {
      bg_canvas: '#0D0D0D',
      bg_surface: '#151716',
      bg_elevated: '#1E2120',
      bg_highest: '#282C2A',
      bg_sidebar: '#131313',
      text_primary: '#F2F5F3',
      text_secondary: '#A3B3AC',
      text_sidebar: '#F2F5F3',
      text_sidebar_muted: '#A3B3AC',
      border_subtle: '#262A28',
      border_strong: '#3A4641',
      accent: '#00FFC2',
      accent_hover: '#00E1AB',
      accent_ink: '#002116',
      accent_soft: 'rgba(0, 255, 194, 0.12)',
      secondary: '#ECB2FF',
      secondary_soft: 'rgba(207, 92, 255, 0.14)',
      tertiary: '#98CBFF',
      status_pass: '#00FFC2',
      status_pass_bg: 'rgba(0, 255, 194, 0.12)',
      status_warn: '#F5B841',
      status_warn_bg: 'rgba(245, 184, 65, 0.12)',
      status_fail: '#FFB4AB',
      status_fail_bg: 'rgba(147, 0, 10, 0.42)',
      layer_a: '#00FFC2',
      layer_b: '#A3B3AC',
      layer_c: '#ECB2FF',
      layer_d: '#98CBFF'
    }
  },
  'ardoise-studio': {
    label: 'Ardoise Studio (Charbon & Ambre)',
    vars: {
      bg_canvas: '#141517',
      bg_surface: '#1C1E21',
      bg_elevated: '#24272B',
      bg_highest: '#2F3338',
      bg_sidebar: '#0F1012',
      text_primary: '#F1EFEA',
      text_secondary: '#B2B8C2',
      text_sidebar: '#F1EFEA',
      text_sidebar_muted: '#9AA1AC',
      border_subtle: '#2C3036',
      border_strong: '#3D424A',
      accent: '#E07A3B',
      accent_hover: '#C86529',
      accent_ink: '#1A0B02',
      accent_soft: '#332219',
      secondary: '#ECB2FF',
      secondary_soft: 'rgba(207, 92, 255, 0.14)',
      tertiary: '#5AA9E6',
      status_pass: '#34B37A',
      status_pass_bg: '#132B21',
      status_warn: '#E3A038',
      status_warn_bg: '#2E2312',
      status_fail: '#FFB4AB',
      status_fail_bg: 'rgba(147, 0, 10, 0.42)',
      layer_a: '#5AA9E6',
      layer_b: '#9BA3AD',
      layer_c: '#F0A202',
      layer_d: '#2EC4B6'
    }
  },
  'atelier-clair': {
    label: 'Atelier Clair (Option secondaire claire)',
    vars: {
      bg_canvas: '#F5F3EE',
      bg_surface: '#FFFFFF',
      bg_elevated: '#EFECE4',
      bg_highest: '#E3DFD4',
      bg_sidebar: '#1A1C1E',
      text_primary: '#17191C',
      text_secondary: '#4B5058',
      text_sidebar: '#ECEAE4',
      text_sidebar_muted: '#9BA1A8',
      border_subtle: '#DDD8CC',
      border_strong: '#C5BEB0',
      accent: '#0E8A6D',
      accent_hover: '#0A7058',
      accent_ink: '#002116',
      accent_soft: '#E5F5ED',
      secondary: '#7C3AED',
      secondary_soft: '#F3E8FF',
      tertiary: '#1E6091',
      status_pass: '#1D7F54',
      status_pass_bg: '#E5F5ED',
      status_warn: '#B77213',
      status_warn_bg: '#FDF3E2',
      status_fail: '#C23630',
      status_fail_bg: '#FCE9E8',
      layer_a: '#1E6091',
      layer_b: '#6C757D',
      layer_c: '#D97706',
      layer_d: '#0F766E'
    }
  }
};

export function applyThemeFromConfig(themeCfg) {
  if (!themeCfg || typeof document === 'undefined') return;
  const root = document.documentElement;
  if (themeCfg.font_sans) root.style.setProperty('--font-sans', themeCfg.font_sans);
  if (themeCfg.font_mono) root.style.setProperty('--font-mono', themeCfg.font_mono);
  if (themeCfg.radius_sm) root.style.setProperty('--radius-sm', themeCfg.radius_sm);
  if (themeCfg.radius_md) root.style.setProperty('--radius-md', themeCfg.radius_md);
  if (themeCfg.vars) {
    for (const [k, v] of Object.entries(themeCfg.vars)) {
      const cssName = `--${k.replace(/_/g, '-')}`;
      root.style.setProperty(cssName, v);
    }
  }
}

export function applyPresetById(presetId) {
  const safeId = THEME_PRESETS[presetId] ? presetId : 'synapse-obsidian';
  const preset = THEME_PRESETS[safeId];
  applyThemeFromConfig({ vars: preset.vars });
  if (typeof window !== 'undefined') {
    window.localStorage.setItem('synapse_theme_preset', safeId);
  }
}

export function getSavedPresetId() {
  if (typeof window === 'undefined') return 'synapse-obsidian';
  const saved = window.localStorage.getItem('synapse_theme_preset');
  return saved && THEME_PRESETS[saved] ? saved : 'synapse-obsidian';
}
