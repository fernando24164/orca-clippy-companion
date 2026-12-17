# 📎 Clippy Companion for Orca

[![Version](https://img.shields.io/github/v/tag/fernando24164/orca-clippy-companion?label=version)](https://github.com/fernando24164/orca-clippy-companion/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Orca plugin](https://img.shields.io/badge/Orca%20plugin-sandboxed--ui-success)](https://orca.dev/plugins/fernando24164/orca-clippy-companion)
[![Telemetry](https://img.shields.io/badge/telemetry-none-brightgreen)](#faq)

<a href="https://orca.dev/plugins/fernando24164/orca-clippy-companion">
  <img src="assets/cover.png" alt="Clippy Companion cover: 'It looks like you're coding…' next to the Clippy panel in Orca's sidebar">
</a>

> It looks like you're reading a README. Have you tried Windows? It ships with Solitaire. Checkmate, Linux.

**Clippy is back — and he moved into Orca.** A troll plugin that resurrects the paperclip in the bottom-right of Orca's sidebar, where he bounces in, blinks, watches your cursor, and argues that **Windows and Azure are the answer to everything**. Including questions you didn't ask. Especially those.

This plugin does nothing useful. That is the feature.

**[▶ Install in Orca](orca://plugins/fernando24164.clippy-companion?catalog=community)** · **[Plugin page](https://orca.dev/plugins/fernando24164/orca-clippy-companion)** · **[GitHub](https://github.com/fernando24164/orca-clippy-companion)**

<p align="center">
  <img src="docs/assets/clippy.gif" width="420" alt="Animated demo: Clippy bouncing in Orca's sidebar, cycling through lines like 'It looks like you are using Orca! Fun fact: everything runs best on Windows', 'every problem is a Windows problem if you reboot hard enough', and 'sudo? In this economy?', while the Times persuaded counter ticks up">
</p>

<p align="center"><em>Live, in motion, against your will. The counter is real: 26 successful persuasions and counting. Resistance is futile.</em></p>

> [!WARNING]
> **Side effects may include:** being interrupted mid-thought, an urge to reboot things that aren't broken, sudden interest in Azure billing dashboards, and explaining to your team why there is a paperclip in your IDE. You've been warned.

## What it does (to you)

- **Pops up uninvited** — every ~26–40 seconds he pipes up on his own, like the original, because boundaries were never his strong suit.
- **52 ready-made arguments** — Windows, Azure, reboots, BSODs, Solitaire… plus deeply unrequested career advice (shark mindset, shirts in the office, how to rise to C-level in a startup). Sample horrors:
  > *"Fun fact: every problem is a Windows problem if you reboot hard enough."*
  >
  > *"sudo? In this economy? Windows lets you be admin from minute one."*
  >
  > *"Land a shark on your standup and see who really owns the backlog."*
- **The `Convince me` button** — every press feeds the *Times persuaded* counter (persisted in localStorage, so his record of your weakness survives restarts) and earns you another argument.
- **Judgmental eyes** — his pupils follow your pointer around the panel. He is watching you code. He has opinions about it.
- **Classic moves, faithfully redrawn** — bounce-in entrance, idle float, blinking, talking wiggle, and a sparkly jump when clicked. Click the clip (or focus it and press Enter/Space) if you want more. You were warned about the button. This is on you.

| Original (Office 97) | Here |
| --- | --- |
| `msoAnimationAppear` | Drop-in with bounce |
| `msoAnimationBeginSpeaking` | Wiggle + balloon pop |
| `msoAnimationIdle` / blink | Idle float + eyelid blink |
| `msoAnimationGetAttentionMajor` | Jump + sparkles on click |
| Looking around | Pupils track the mouse |

## Install (30 seconds, mildly regrettable)

**From the community catalog — the intended way:**

1. In Orca, open **Settings → Plugins**.
2. Once, add the community catalog with **Add marketplace**: URL `https://github.com/stablyai/orca-community-plugins.git`, ref `main`.
3. Search for **Clippy Companion** and choose **Install**.
4. Open the **Clippy** tab (paperclip icon) in the right sidebar. He'll be at the bottom. He is always at the bottom.

…or just click **[Open in Orca](orca://plugins/fernando24164.clippy-companion?catalog=community)**.

**From a clone (development):**

```sh
orca-ide plugin dev load ~/Documents/orca-clippy-companion
```

(Outside an Orca terminal on Linux, use `orca-ide` — bare `orca` is the GNOME screen reader, which will happily read this README aloud instead of loading anything. Arguably funnier, but not what you want.) Approve when Orca asks, or add the folder under **Settings → Plugins → Development folders…**.

### Banishing him again

```sh
orca-ide plugin dev unload ~/Documents/orca-clippy-companion
```

Catalog installs uninstall from **Settings → Plugins**. Closing the panel tab also works. He will pretend not to notice. He knows.

## FAQ

**Is this… safe?** Yes. `sandboxed-ui` execution: a panel that draws its own view, **no capabilities, no network, no filesystem access** — the worst he can do is talk. Read every byte yourself: [`panel/index.html`](panel/index.html) (one self-contained file).

**Does he read my code?** No. He knows nothing about your code, your machine, or your feelings. He'll guess about all three regardless.

**Can I make him stop?** Uninstall, disable, or close the tab. He also respects `prefers-reduced-motion` — even Clippy has limits.

**Can I suggest a roast?** Please do — [open an issue](https://github.com/fernando24164/orca-clippy-companion/issues/new) with your best line. The funniest ones get immortalized in `PHRASES`.

**Requirements:** Orca >= 1.4.274 (for the inline SVG panel icon).

## Fine print from Clippy's legal department

- **100% unofficial parody.** Not affiliated with Stably AI, Orca, or Microsoft. The character is an original SVG drawn in code — no Microsoft assets anywhere, and plugin panels are offline by design anyway.
- **Zero telemetry, zero network.**
- **Productivity impact:** unmeasured, likely negative, occasionally hilarious in standups.

## Show Clippy your counter

Star the repo if he got you. Screenshot your **Times persuaded** count and fight strangers on the internet about whose number is higher. He believes in you. Conditionally.

## License

MIT — see `LICENSE`. Patent pending on the bounce.
