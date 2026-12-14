# 📎 Clippy Companion for Orca

> It looks like you're reading a README. Have you tried Windows? It ships with Solitaire. Checkmate, Linux.

A **troll plugin** that resurrects Clippy in the bottom-right corner of Orca's right sidebar — where he bounces in, blinks, watches your cursor, and spends his entire existence trying to convince you that **Windows and Azure are the answer to everything**. Including questions you didn't ask. Especially those.

This plugin does nothing useful. That is the feature.

<p align="center">
  <img src="docs/assets/clippy-panel.png" width="360" alt="Clippy the paperclip in Orca's sidebar saying: It looks like you're using Orca! Fun fact: everything runs best on Windows. Even things that do not run on Windows. Especially those. — with a 'Convince me' button and a 'Times persuaded: 26' counter">
</p>

<p align="center"><em>Clippy, live in Orca's sidebar (cropped to the part where he sits — the rest is empty sidebar he refuses on principle to fill). Screenshot via <code>orca-ide plugin shot</code>. Note the counter: 26 successful persuasions and counting. Resistance is futile.</em></p>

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

## Install (the summoning ritual)

```sh
orca-ide plugin dev load ~/Documents/orca-clippy-companion
```

(Outside an Orca terminal on Linux, use `orca-ide` — bare `orca` is the GNOME screen reader, which will happily read this README aloud instead of loading anything. Arguably funnier, but not what you want.)

Approve when Orca asks — it's a sandboxed panel with no filesystem access, no capabilities, and the network closed, so the worst he can do is talk. Or just add the folder under **Settings → Plugins → Development folders…**.

Then open the **Clippy** tab (paperclip icon) in the right sidebar. He'll be at the bottom. He is always at the bottom.

### Banishing him again

```sh
orca-ide plugin dev unload ~/Documents/orca-clippy-companion
```

Closing the panel tab also works. He will pretend not to notice. He knows.

## Requirements

- Orca >= 1.4.274 (for the inline SVG panel icon)

## Fine print from Clippy's legal department

- **100% unofficial parody.** Not affiliated with Stably AI, Orca, or Microsoft. The character is an original SVG drawn in code — no Microsoft assets anywhere, and plugin panels are offline by design anyway.
- **Zero telemetry, zero network.** He knows nothing about your code, your machine, or your feelings. He'll guess about all three regardless.
- **The only mercy:** he respects `prefers-reduced-motion`. Even Clippy has limits.
- **Productivity impact:** unmeasured, likely negative, occasionally hilarious in standups.

## License

MIT — see `LICENSE`. Patent pending on the bounce.
