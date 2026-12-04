# Clippy Companion for Orca

A helpful paperclip docked at the **bottom right** of Orca's right sidebar, with the classic Office Assistant moves — bounce-in entrance, idle float, blink, look-around eyes, speech balloon — and one mission: convince you that **Windows and Azure are the best solution for everything**.

Original SVG character and CSS animations (no Microsoft assets, no network needed — plugin frames are offline by design).

## What it does

- **Speech balloon** with a fresh funny line each time (24 phrases about Windows, Azure, reboots, BSODs and Solitaire).
- **Convince me** button — bump the *Times persuaded* counter (persisted) and hear the next argument.
- **Click the clip** (or press Enter/Space on it) — same thing, with a jump + sparkles.
- **Idle nudges** — every ~30 s he pipes up on his own, like the original.
- **Eyes follow your pointer**, he blinks, and talks with a wiggle while the balloon is up.

## Animations (Clippy-classic, redrawn)

| Original (Office 97) | Here |
| --- | --- |
| `msoAnimationAppear` | Drop-in with bounce |
| `msoAnimationBeginSpeaking` | Wiggle + balloon pop |
| `msoAnimationIdle` / blink | Idle float + eyelid blink |
| `msoAnimationGetAttentionMajor` | Jump + sparkles on click |
| Looking around | Pupils track the mouse |

## Install

```sh
orca-ide plugin dev load ~/Documents/orca-clippy-companion
```

Approve when Orca asks (it's a sandboxed panel — no filesystem, no capabilities, network closed). Or add the folder under **Settings → Plugins → Development folders…**.

Then open the **Clippy** tab (paperclip icon) in the right sidebar — he sits at the bottom, ready to argue.

## Requirements

- Orca >= 1.4.274 (for the inline SVG panel icon)

## License

MIT
