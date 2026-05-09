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
          header: "Playfair Display",   // Scholarly serif for headings
          body: "Source Serif 4",       // Readable serif body, academic feel
          code: "JetBrains Mono",       // Clean, modern monospace
        },
        colors: {
          lightMode: {
            light: "#f7f6f1",           // Warm off-white, like aged paper
            lightgray: "#e8e6df",       // Subtle warm gray
            gray: "#a8a49c",            // Muted mid-tone
            darkgray: "#3d3b36",        // Deep warm charcoal for body text
            dark: "#1a1917",            // Near-black for headings
            secondary: "#2c4a6e",       // Deep navy — primary accent
            tertiary: "#5c7fa3",        // Steel blue — secondary accent
            highlight: "rgba(44, 74, 110, 0.08)",    // Soft navy wash
            textHighlight: "#f0e68c99",              // Muted yellow highlight
          },
          darkMode: {
            light: "#13120f",           // Deep warm black
            lightgray: "#252420",       // Subtle dark warm gray
            gray: "#5c5a55",            // Mid-tone warm gray
            darkgray: "#ccc9c0",        // Warm light gray for body text
            dark: "#f0ede6",            // Warm off-white for headings
            secondary: "#7fa8cc",       // Softened steel blue
            tertiary: "#a3c4e0",        // Light sky blue accent
            highlight: "rgba(127, 168, 204, 0.12)",  // Subtle blue wash
            textHighlight: "#8a7a2299",              // Muted gold highlight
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
