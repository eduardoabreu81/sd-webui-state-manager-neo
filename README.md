<div align="center">
  <img src=".github/logo.png" alt="State Manager Neo"/>
</div>

# 💾 State Manager Neo

<div align="center">

[![Forge Neo](https://img.shields.io/badge/Forge-Neo-blue)](https://github.com/Haoming02/sd-webui-forge-classic/tree/neo)
[![reForge](https://img.shields.io/badge/reForge-Gradio_6-blue)](https://github.com/Panchovix/stable-diffusion-webui-reForge)
[![Gradio](https://img.shields.io/badge/Gradio-4.40_%7C_6-orange)](https://gradio.app/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Version](https://img.shields.io/badge/Version-0.0.6-blueviolet.svg)](#-whats-new)

> **Extension for [Stable Diffusion WebUI Forge Neo](https://github.com/Haoming02/sd-webui-forge-classic/tree/neo) and [reForge](https://github.com/Panchovix/stable-diffusion-webui-reForge)**

</div>

Save your full txt2img/img2img setup once — model, sampler, prompts, Hires settings, scripts, and all UI values — and bring it back instantly whenever you need it.

---

## 📋 Table of Contents

- [What's New](#-whats-new)
- [Roadmap](#️-roadmap)
- [Features](#-features)
- [Installation](#-installation)
- [Quick Start](#-quick-start)
- [Credits](#-credits)

---

## 🆕 What's New

### v0.0.6 — Steps, CFG And Size On Forge Neo

- **Steps, CFG, Shift, sampler, schedule type, width and height are saved again on Forge Neo** - current Forge Neo leaves these controls out of the settings State Manager reads, so on a fresh install (or a clean `ui-config.json`) configs were saved and applied without them. Shift (Distilled CFG on Flux) is kept per tab and for the Hires fix. Hires steps, Hires CFG, Hires resize, Hires sampler and Hires schedule type come back too
- **Configs you saved before keep working as they did** - applying one of them leaves steps, CFG and size as they are, since it never recorded them; save it again to include them

Full version history: [Changelog](https://github.com/eduardoabreu81/sd-webui-state-manager-neo/wiki/Changelog) on the wiki.

---

## 🗺️ Roadmap

### v0.0.6 — Steps, CFG and Size on Forge Neo *(complete)* ✅

### v0.0.5 — Runs on reForge *(complete)* ✅

### v0.0.4 — Size, Hires and Distilled CFG on Forge Neo 2.31 *(complete)* ✅

### v0.0.3 — Reliable Application and Portable Configs *(complete)* ✅

### v0.0.2 — Version History UX *(complete)* ✅

### v0.1.0 *(planned)*

- Expanded field coverage (Refiner and script-specific values)
- Better metadata options for configs
- Thumbnail support in History version cards

### v0.2.0 *(planned)*

- Pinned/favorite config improvements
- Batch config import/export and migration tools
- Side-by-side version comparison tools

---

## 🎯 Features

> ⭐ = exclusive to Neo fork

### 💾 Save and Restore

- Save complete txt2img or img2img state in one click
- Restore full config or apply selected fields only
- Works well for frequent style/project switching
- Startup auto-apply option for default configs
- Application result with expandable per-field details and one-level Undo

### 🗂️ Config Workflow

- Named reusable configs with search and filter support
- **Save Changes** flow for iterative edits without losing previous state
- Inspector shows which fields differ between saved config and current UI
- Individual portable JSON export/import with a preview and explicit confirmation

### 📜 History Workflow ⭐

- Every Save Changes archives the previous config version automatically
- Version list shows version number, timestamp, and change summary
- Click any version card to preview it in the inspector — without applying
- Restore exactly the version you want with a single click
- History reloads automatically after each Save Changes

---

## 📦 Installation

1. Open Forge Neo or reForge and go to **Extensions**
2. Click **Install from URL**
3. Paste:

```text
https://github.com/eduardoabreu81/sd-webui-state-manager-neo
```

4. Click **Install** and reload the WebUI

> ⚠️ This extension is for **Forge Neo** and **reForge** only.
>
> For other environments, use the original [sd-webui-state-manager](https://github.com/SenshiSentou/sd-webui-state-manager).

---

## 🚀 Quick Start

1. Set up your generation screen the way you want
2. Open State Manager, click **Save Config**, enter a name and press **Enter** or **Save**
3. Change your UI settings and click **Save Changes** to update the config
4. Go to **History** to see the version trail for that config
5. Click any version card to preview the diff — then hit **Restore** to apply it

After a complete application, check the result above the list. **Details** identifies
fields that are unavailable or failed; **Undo** restores the preceding values. Undo
is kept in memory until the next complete application or page reload. It does not
create history entries and does not cover individual inspector field loads. If
some fields cannot be restored, Undo retains those fields for a retry. Later edits
to fields covered by Undo will also be replaced when you use it.

To share an entry, select it and click **Export JSON** in the inspector. The file
contains saved defaults plus explicit overrides, including prompts and options.
It excludes history, entry identity, thumbnails, and model files.

To bring it back, click **Import JSON** in the list toolbar, choose the file, review
**Preview values**, and edit the import name if needed. **Import as New Config**
waits for successful storage. Matching names still create separate entries. Import
preserves unsupported fields so you can move the file between installations; it
does not apply values or install models/extensions. Version 1 files are limited
to 2 MB and 1,000 settings per map.

Application results verify UI values and the options API after writing them.
Model loading and generation remain the responsibility of the Forge host.

---

## 📄 Credits

- 🧩 [sd-webui-state-manager](https://github.com/SenshiSentou/sd-webui-state-manager) by SenshiSentou — original project and core architecture
- 🔧 [sd-webui-state-manager-continued](https://github.com/dane-9/sd-webui-state-manager-continued) by dane-9 — continued maintenance and fixes
- 🧱 [Forge Neo](https://github.com/Haoming02/sd-webui-forge-classic/tree/neo) by Haoming02 — platform this extension targets
- 🧱 [reForge](https://github.com/Panchovix/stable-diffusion-webui-reForge) by Panchovix — also supported, on Gradio 6

### What Is Different In This Neo Fork

- ⭐ Version-focused History workflow (preview-first cards + restore by version)
- ⭐ History reloads automatically after Save Changes
- 🛡️ Safer restore behavior — browse versions without destructive auto-apply
- 🎯 Forge Neo-specific compatibility hardening for state capture and restore
- 🧭 Cleaner config iteration with Save Changes + full version trail

---

## 📜 License

MIT — see [LICENSE](LICENSE)

---

<div align="center">

Made with ❤️ for the Stable Diffusion community

**[Report Bug](https://github.com/eduardoabreu81/sd-webui-state-manager-neo/issues)** • **[Request Feature](https://github.com/eduardoabreu81/sd-webui-state-manager-neo/issues)** • **[Discussions](https://github.com/eduardoabreu81/sd-webui-state-manager-neo/discussions)** • **[☕ Ko-fi](https://ko-fi.com/eduardoabreu81)**

<sub>More Forge Neo extensions at <a href="https://eduardoabreu81.github.io/">eduardoabreu81.github.io</a></sub>

</div>
