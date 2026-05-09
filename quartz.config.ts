import { QuartzConfig } from "./quartz/cfg"
import * as Plugin from "./quartz/plugins"

/**
 * Quartz 4 Configuration
 *
 * See https://quartz.jzhao.xyz/configuration for more information.
 */
const config: QuartzConfig = {
  configuration: {
    pageTitle: "Quartz 4",
    pageTitleSuffix: "",
    enableSPA: true,
    enablePopovers: true,
    analytics: {
      provider: "plausible",
    },
    locale: "en-US",
    baseUrl: "quartz.jzhao.xyz",
    ignorePatterns: ["private", "templates", ".obsidian"],
    defaultDateType: "modified",
    theme: {
      fontOrigin: "googleFonts",
      cdnCaching: true,
      typography: {
        header: "Inter",
        body: "Inter",
        code: "JetBrains Mono",
      },
      colors: {
        lightMode: {
          light: "#fdf6f0",       // Warm cream — easier on eyes than stark white
          lightgray: "#f0e8df",   // Parchment — card surfaces, dividers
          gray: "#c4b8ae",        // Dusty rose-beige — metadata, timestamps
          darkgray: "#3d3530",    // Warm charcoal — body text (softer than pure #424242)
          dark: "#1e1714",        // Deep warm brown-black — headings
          secondary: "#3aaa6a",   // Sage green — links, active states
          tertiary: "#7dcba0",    // Pale sage — hover states, decorative accents
          highlight: "rgba(58, 170, 106, 0.08)",  // Barely-there green blush
          textHighlight: "#f9e4b7bb",             // Soft butter yellow — text selection
        },
        darkMode: {
          light: "#1a1714",       // Deep warm brown-black — same family as light mode dark
          lightgray: "#252019",   // Slightly lighter — card surfaces, code blocks
          gray: "#6b5f55",        // Warm mid-tone — muted UI elements
          darkgray: "#e0d4c8",    // Warm off-white — body text (not cold gray)
          dark: "#f5ede4",        // Cream white — headings (warm, not blinding)
          secondary: "#6dcc96",   // Lighter sage — links pop on dark bg without neon vibes
          tertiary: "#9ddbb8",    // Pale sage hover
          highlight: "rgba(109, 204, 150, 0.10)", // Subtle sage glow
          textHighlight: "#b8943a99",             // Muted gold — warm complement to sage
        },
      },
    },
  },
  plugins: {
    transformers: [
      Plugin.FrontMatter(),
      Plugin.CreatedModifiedDate({
        priority: ["frontmatter", "git", "filesystem"],
      }),
      Plugin.SyntaxHighlighting({
        theme: {
          light: "github-light",
          dark: "github-dark",
        },
        keepBackground: false,
      }),
      Plugin.ObsidianFlavoredMarkdown({ enableInHtmlEmbed: false }),
      Plugin.GitHubFlavoredMarkdown(),
      Plugin.TableOfContents(),
      Plugin.CrawlLinks({ markdownLinkResolution: "shortest" }),
      Plugin.Description(),
      Plugin.Latex({ renderEngine: "katex" }),
    ],
    filters: [Plugin.RemoveDrafts()],
    emitters: [
      Plugin.AliasRedirects(),
      Plugin.ComponentResources(),
      Plugin.ContentPage(),
      Plugin.FolderPage(),
      Plugin.TagPage(),
      Plugin.ContentIndex({
        enableSiteMap: true,
        enableRSS: true,
      }),
      Plugin.Assets(),
      Plugin.Static(),
      Plugin.Favicon(),
      Plugin.NotFoundPage(),
      // Comment out CustomOgImages to speed up build time
      Plugin.CustomOgImages(),
    ],
  },
}

export default config