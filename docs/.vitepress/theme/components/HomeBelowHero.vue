<script setup lang="ts">
const features = [
  {
    title: "Golden path that runs",
    detail:
      "From rfinit create to a passing smoke test — validated with uv, rfbrowser init, and robot tests/ui/.",
    icon: "lightning",
  },
  {
    title: "Ecosystem-native",
    detail:
      "Browser means robotframework-browser. Layout mirrors real web UI teams — pages, resources, locators, config.",
    icon: "puzzle",
  },
  {
    title: "Copy-paste CLI",
    detail:
      "Interactive prompts with sensible defaults — or fully scripted via --non-interactive and YAML config.",
    icon: "terminal",
  },
  {
    title: "Custom / None",
    detail:
      "Generic scaffold when you bring your own libraries. No fake supports-everything matrix.",
    icon: "compass",
  },
];

const stack = [
  { label: "Web + RF Browser", status: "Stable" },
  { label: "pip + GitHub Actions", status: "Stable" },
  { label: "uv (optional)", status: "Stable" },
  { label: "Allure (optional)", status: "Wired" },
  { label: "Custom / None", status: "Stable" },
  { label: "Selenium / GitLab / Mobile", status: "Preview" },
];

const statusToVariant = (status: string) => status.toLowerCase();
</script>

<template>
  <div class="home-below">
    <!-- FEATURES -->
    <section class="rf-features">
      <div class="rf-features-grid">
        <article
          v-for="f in features"
          :key="f.title"
          class="rf-feature"
        >
          <div class="rf-feature-icon" :data-icon="f.icon">
            <svg v-if="f.icon === 'lightning'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2 3 14h7l-1 8 10-12h-7z"/></svg>
            <svg v-else-if="f.icon === 'puzzle'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 4a2 2 0 1 0-4 0v3H7a2 2 0 0 0-2 2v3h3a2 2 0 1 1 0 4H5v3a2 2 0 0 0 2 2h3v-3a2 2 0 1 1 4 0v3h3a2 2 0 0 0 2-2v-3h-3a2 2 0 1 1 0-4h3V9a2 2 0 0 0-2-2h-3z"/></svg>
            <svg v-else-if="f.icon === 'terminal'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 8l4 4-4 4M13 16h6"/><rect x="3" y="4" width="18" height="16" rx="2"/></svg>
            <svg v-else-if="f.icon === 'compass'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/></svg>
          </div>
          <h3 class="rf-feature-title">{{ f.title }}</h3>
          <p class="rf-feature-detail">{{ f.detail }}</p>
        </article>
      </div>
    </section>

    <!-- TERMINAL -->
    <section class="rf-section">
      <div class="rf-section-head">
        <span class="rf-eyebrow">Try it</span>
        <h2>From zero to a passing test</h2>
      </div>
      <div class="rf-terminal">
        <div class="rf-terminal-chrome">
          <span class="rf-dot rf-dot-red" />
          <span class="rf-dot rf-dot-yellow" />
          <span class="rf-dot rf-dot-green" />
          <span class="rf-terminal-title">~/projects · zsh</span>
        </div>
        <pre class="rf-terminal-body"><code><span class="t-prompt">$</span> <span class="t-cmd">pip install rfinit</span>

<span class="t-prompt">$</span> <span class="t-cmd">rfinit create shop-checkout</span>
  <span class="t-dim"># Press Enter through the prompts (defaults are golden path)</span>

<span class="t-prompt">$</span> <span class="t-cmd">cd shop-checkout && pip install -e .</span>
<span class="t-prompt">$</span> <span class="t-cmd">rfbrowser init</span>
<span class="t-prompt">$</span> <span class="t-cmd">robot tests/ui/</span>

<span class="t-ok">✓ 1 test, 1 passed</span></code></pre>
      </div>
    </section>

    <!-- STACK -->
    <section class="rf-section">
      <div class="rf-section-head">
        <span class="rf-eyebrow">Alpha</span>
        <h2>What works today</h2>
      </div>
      <div class="rf-chips">
        <span
          v-for="row in stack"
          :key="row.label"
          :class="['rf-chip', `rf-chip--${statusToVariant(row.status)}`]"
        >
          <span class="rf-chip-dot" />
          {{ row.label }}
          <span class="rf-chip-status">{{ row.status }}</span>
        </span>
      </div>
      <p class="rf-section-cta">
        <a href="/guide/alpha-stack">Full support matrix →</a>
      </p>
    </section>
  </div>
</template>
