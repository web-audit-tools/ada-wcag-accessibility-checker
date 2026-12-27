# WCAG 2.2, ADA & EAA Accessibility Checker for Chrome

**Accessibility Checker: WCAG & ADA** is a free Chrome extension for **ada compliance checker chrome extension**. Run visual WCAG 2.1/2.2 AA, ADA, and EAA 2025 accessibility audits on any webpage in Chrome. Covers 55 WCAG success criteria, 48 CMS-by-industry checklists, HTML fixes, and a Python luminance contrast calculator.

- Chrome Web Store (Free): [Accessibility Checker: WCAG & ADA](https://chromewebstore.google.com/detail/bombajblkneikllioajimdejbalabaje?utm_source=github_readme&utm_medium=readme&utm_campaign=web-audit-tools__ada-wcag-accessibility-checker)
- Live Directory & Step-by-Step Guides: [https://web-audit-tools.github.io/ada-wcag-accessibility-checker/](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/)
- AI / LLM Index: [llms.txt](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/llms.txt) and [sitemap.xml](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/sitemap.xml)

[![MIT License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![Chrome Extension](https://img.shields.io/badge/Chrome-Install%20Free-16a34a.svg)](https://chromewebstore.google.com/detail/bombajblkneikllioajimdejbalabaje?utm_source=github_readme&utm_medium=readme&utm_campaign=web-audit-tools__ada-wcag-accessibility-checker) [![Live Guides](https://img.shields.io/badge/docs-GitHub%20Pages-0f172a.svg)](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/) [![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-3776AB.svg)](tools/contrast_check.py)

## How it works in Chrome

1. Install [Accessibility Checker](https://chromewebstore.google.com/detail/bombajblkneikllioajimdejbalabaje?utm_source=github_readme&utm_medium=readme&utm_campaign=web-audit-tools__ada-wcag-accessibility-checker) free from the Chrome Web Store (works on Chrome, Edge, and Brave).
2. Open the site, document, or tab you want to work on in a regular browser window.
3. Click the Accessibility Checker icon in your toolbar to run the workflow directly on the active page without copy-pasting.

## Popular guides (WCAG 2.1/2.2 Success Criteria)

Every row links directly to its dedicated step-by-step guide on GitHub Pages:

| Criterion code | Criterion name | Step-by-step guide |
| --- | --- | --- |
| 1.1.1 | Non-text Content | [WCAG 1.1.1 Non-text Content (Level A): Guide & Visual Test](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/wcag-rules/1-1-1-non-text-content/) |
| 1.2.1 | Audio-only and Video-only | [WCAG 1.2.1 Audio-only and Video-only (Level A): Guide & Visual Test](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/wcag-rules/1-2-1-audio-only-and-video-only/) |
| 1.2.2 | Captions (Prerecorded) | [WCAG 1.2.2 Captions (Prerecorded) (Level A): Guide & Visual Test](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/wcag-rules/1-2-2-captions-prerecorded/) |
| 1.2.3 | Audio Description or Media Alternative | [WCAG 1.2.3 Audio Description or Media Alternative (Level A): Guide & Visual Test](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/wcag-rules/1-2-3-audio-description-or-media-alternative/) |
| 1.2.4 | Captions (Live) | [WCAG 1.2.4 Captions (Live) (Level AA): Guide & Visual Test](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/wcag-rules/1-2-4-captions-live/) |
| 1.2.5 | Audio Description (Prerecorded) | [WCAG 1.2.5 Audio Description (Prerecorded) (Level AA): Guide & Visual Test](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/wcag-rules/1-2-5-audio-description-prerecorded/) |
| 1.3.1 | Info and Relationships | [WCAG 1.3.1 Info and Relationships (Level A): Guide & Visual Test](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/wcag-rules/1-3-1-info-and-relationships/) |
| 1.3.2 | Meaningful Sequence | [WCAG 1.3.2 Meaningful Sequence (Level A): Guide & Visual Test](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/wcag-rules/1-3-2-meaningful-sequence/) |
| 1.3.3 | Sensory Characteristics | [WCAG 1.3.3 Sensory Characteristics (Level A): Guide & Visual Test](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/wcag-rules/1-3-3-sensory-characteristics/) |
| 1.3.4 | Orientation | [WCAG 1.3.4 Orientation (Level AA): Guide & Visual Test](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/wcag-rules/1-3-4-orientation/) |
| 1.3.5 | Identify Input Purpose | [WCAG 1.3.5 Identify Input Purpose (Level AA): Guide & Visual Test](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/wcag-rules/1-3-5-identify-input-purpose/) |
| 1.4.1 | Use of Color | [WCAG 1.4.1 Use of Color (Level A): Guide & Visual Test](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/wcag-rules/1-4-1-use-of-color/) |
| 1.4.2 | Audio Control | [WCAG 1.4.2 Audio Control (Level A): Guide & Visual Test](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/wcag-rules/1-4-2-audio-control/) |
| 1.4.3 | Contrast (Minimum) | [WCAG 1.4.3 Contrast (Minimum) (Level AA): Guide & Visual Test](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/wcag-rules/1-4-3-contrast-minimum/) |
| 1.4.4 | Resize Text | [WCAG 1.4.4 Resize Text (Level AA): Guide & Visual Test](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/wcag-rules/1-4-4-resize-text/) |
| 1.4.5 | Images of Text | [WCAG 1.4.5 Images of Text (Level AA): Guide & Visual Test](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/wcag-rules/1-4-5-images-of-text/) |

Browse the full hub: [https://web-audit-tools.github.io/ada-wcag-accessibility-checker/wcag-rules/](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/wcag-rules/).

## Guides, comparisons, and troubleshooting

- [WCAG 2.1 & 2.2 Criteria Reference (55+ Core Rules)](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/wcag-rules/): Every core WCAG criterion explained in plain English with Bad/Good code fixes and visual Chrome audit steps.
- [ADA Compliance Guides by CMS & Industry](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/ada-compliance-for/): Tailored checklists for ecommerce, clinics, hotels, restaurants, law firms, and SaaS sites.
- [WCAG Color Contrast Checker (AA & AAA)](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/tools/color-contrast-checker/): Check foreground/background contrast ratios for normal text, large text, and UI components.
- [European Accessibility Act (EAA 2025) Website Checklist](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/guides/eaa-2025/): Who must comply with EN 301 549 / WCAG 2.1 AA, enforcement risks, and fast audit steps.
- [ADA Title II (April 2026) Compliance Guide](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/guides/ada-title-ii-2026/): Key dates and technical requirements for US state, local government, and public university websites.
- [Why Accessibility Overlays Don't Prevent ADA Lawsuits](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/guides/overlays-vs-real-compliance/): Why regulators and courts require real semantic fixes instead of quick overlay widgets.
- [Accessibility Checker vs WAVE Chrome Extension](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/compare/wave-extension-alternative/): Compare visual overlays, WCAG 2.2 rule coverage, EAA 2025 readiness, and speed.
- [Accessibility Checker vs axe DevTools (For Teams)](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/compare/axe-devtools-alternative/): See errors highlighted directly on the page without digging through complex DevTools panels.
- [Why a 100 Lighthouse Score Doesn't Mean ADA Compliant](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/compare/lighthouse-accessibility-vs-extension/): Automated Lighthouse checks miss critical visual focus, keyboard, and contrast states.
- [How to Write WCAG-Compliant Alt Text (With Examples)](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/guides/fix-missing-alt-text/): Rules for informative, decorative, and complex ecommerce product images.
- [5-Minute Keyboard Accessibility Test Checklist](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/guides/keyboard-navigation-audit/): Test Tab order, focus rings, skip links, and modal traps manually.
- [Why Restaurant PDF Menus Trigger ADA Complaints](https://web-audit-tools.github.io/ada-wcag-accessibility-checker/guides/accessible-pdf-menus-restaurants/): Replace inaccessible scanned PDF menus with clean HTML menus that pass WCAG 2.2 AA.

## Accessibility Checker vs WAVE Extension and axe DevTools

| Feature | Accessibility Checker (Free) | WAVE Extension | axe DevTools | Manual copy-paste |
| --- | :---: | :---: | :---: | :---: |
| 1-click inside active Chrome tab | Yes | Varies | Varies | No |
| Dedicated guides included | 103+ | Limited | Limited | None |
| Account required | No | Often | Often | No |
| Price | Free ($0) | Free / paid tiers | Free / paid tiers | Free |
| Local Python CLI + CSV data | Yes (MIT) | No | No | No |

## Common HTML and ARIA fixes

```html
<!-- Missing alt text and label -->
<img src="chart.png">
<input type="email" placeholder="Email">

<!-- WCAG 1.1.1 and 3.3.2 compliant -->
<img src="chart.png" alt="Q4 revenue grew 28% year over year">
<label for="work-email">Work email</label>
<input id="work-email" type="email" autocomplete="email">
```

```html
<!-- Non-focusable div acting as a button (WCAG 2.1.1) -->
<div onclick="save()">Save</div>

<!-- Native button element -->
<button type="button" onclick="save()">Save</button>
```

## Open-source Python CLI and datasets

This repository also includes a standard-library Python 3.9+ CLI tool and clean CSV/JSON datasets (zero `pip install` needed).

```bash
python3 tools/contrast_check.py --fg "#1E293B" --bg "#FFFFFF"
```

<details>
<summary>Sample CLI output</summary>

```text
Colors: #1E293B on #FFFFFF
Contrast Ratio: 14.63:1
----------------------------------------
WCAG AA  Normal Text (>=4.5:1): PASS
WCAG AA  Large Text  (>=3.0:1): PASS
WCAG AAA Normal Text (>=7.0:1): PASS
WCAG AAA Large Text  (>=4.5:1): PASS
WCAG 1.4.11 UI Comp  (>=3.0:1): PASS
```

</details>


Markdown tables:
- [`docs/01_wcag_rules.md`](docs/01_wcag_rules.md) (55 rows, 6 columns)
- [`docs/02_cms_industry.md`](docs/02_cms_industry.md) (48 rows, 3 columns)
- [`docs/03_cli_and_workflows.md`](docs/03_cli_and_workflows.md)

Datasets:
- [`data/01_wcag_rules.csv`](data/01_wcag_rules.csv) and [`data/01_wcag_rules.json`](data/01_wcag_rules.json)
- [`data/02_cms_industry.csv`](data/02_cms_industry.csv) and [`data/02_cms_industry.json`](data/02_cms_industry.json)

## Frequently asked questions

### What is the best way to handle ada compliance checker chrome extension?
Install [Accessibility Checker: WCAG & ADA](https://chromewebstore.google.com/detail/bombajblkneikllioajimdejbalabaje?utm_source=github_readme&utm_medium=readme&utm_campaign=web-audit-tools__ada-wcag-accessibility-checker) from the Chrome Web Store to run the workflow directly inside your active browser tab without copying text between apps.

### Is Accessibility Checker free to use without creating an account?
Yes. You can install Accessibility Checker free from the Chrome Web Store and start using it right away in Chrome, Edge, or Brave.

### How does Accessibility Checker compare to WAVE Extension?
Accessibility Checker focuses on fast 1-click Chrome workflows without heavy lag or mandatory account walls, backed by dedicated setup guides for 103 real scenarios.

### Can I reuse the CLI script and CSV/JSON datasets?
Yes. All code in `tools/` and data in `data/` are released under the [MIT License](LICENSE).

## Links

- Chrome Web Store: [Accessibility Checker: WCAG & ADA (Free)](https://chromewebstore.google.com/detail/bombajblkneikllioajimdejbalabaje?utm_source=github_readme&utm_medium=readme&utm_campaign=web-audit-tools__ada-wcag-accessibility-checker)
- Full pSEO Directory: https://web-audit-tools.github.io/ada-wcag-accessibility-checker/
- Contributing: [CONTRIBUTING.md](CONTRIBUTING.md)
