import { defineConfig } from "vitepress";

const githubRepo = "https://github.com/your-org/rfinit";

export default defineConfig({
  title: "rfinit",
  titleTemplate: ":title · rfinit",
  description:
    "Scaffold Robot Framework projects — web UI tests with RF Browser, pip, and GitHub Actions.",
  lang: "en-US",
  base: process.env.VITEPRESS_BASE || "/",
  cleanUrls: true,
  lastUpdated: true,
  appearance: "dark",
  head: [
    ["link", { rel: "icon", href: "/logo.svg", type: "image/svg+xml" }],
    ["link", { rel: "preconnect", href: "https://fonts.googleapis.com" }],
    ["link", { rel: "preconnect", href: "https://fonts.gstatic.com", crossorigin: "" }],
    [
      "link",
      {
        rel: "stylesheet",
        href: "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap",
      },
    ],
  ],
  themeConfig: {
    logo: { src: "/logo.svg", alt: "rfinit" },
    siteTitle: "rfinit",
    nav: [
      { text: "Guide", link: "/guide/introduction", activeMatch: "/guide/" },
      { text: "CLI", link: "/reference/cli" },
      { text: "Philosophy", link: "/philosophy" },
      { text: "Roadmap", link: "/roadmap" },
    ],
    sidebar: {
      "/guide/": [
        {
          text: "Start",
          items: [
            { text: "Introduction", link: "/guide/introduction" },
            { text: "Getting Started", link: "/guide/getting-started" },
            { text: "Installation", link: "/guide/installation" },
            { text: "Quick Start", link: "/guide/quick-start" },
          ],
        },
        {
          text: "Stack",
          items: [
            { text: "Supported Alpha Stack", link: "/guide/alpha-stack" },
            { text: "Generated Structure", link: "/guide/project-structure" },
            { text: "Browser Library", link: "/guide/browser-library" },
            { text: "Custom / None", link: "/guide/custom-none" },
            { text: "Allure", link: "/guide/allure" },
            { text: "Demo Recording", link: "/guide/demo-recording" },
          ],
        },
      ],
      "/reference/": [
        {
          text: "Reference",
          items: [{ text: "CLI", link: "/reference/cli" }],
        },
      ],
      "/philosophy": [
        {
          text: "Project",
          items: [
            { text: "Philosophy", link: "/philosophy" },
            { text: "Roadmap", link: "/roadmap" },
            { text: "Contributing", link: "/contributing" },
          ],
        },
      ],
      "/roadmap": [
        {
          text: "Project",
          items: [
            { text: "Philosophy", link: "/philosophy" },
            { text: "Roadmap", link: "/roadmap" },
            { text: "Contributing", link: "/contributing" },
          ],
        },
      ],
      "/contributing": [
        {
          text: "Project",
          items: [
            { text: "Philosophy", link: "/philosophy" },
            { text: "Roadmap", link: "/roadmap" },
            { text: "Contributing", link: "/contributing" },
          ],
        },
      ],
    },
    outline: { level: [2, 3], label: "On this page" },
    socialLinks: [{ icon: "github", link: githubRepo }],
    search: { provider: "local" },
    darkModeSwitchLabel: "Theme",
    footer: {
      message: "Public alpha · Web · Browser · uv · GitHub",
      copyright: "MIT License",
    },
    editLink: {
      pattern: `${githubRepo}/edit/main/docs/:path`,
      text: "Edit on GitHub",
    },
    docFooter: {
      prev: "Previous",
      next: "Next",
    },
  },
});
