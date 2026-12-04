# Ren'Py 8 & Godot 4 UI + Adaptive 1.8kHz Audio Kits (Pure MIT Code + Live Previews) 🎮

> **No-Download Interactive Browser Previews (Mobile + Desktop)**: 👉 **[Test All 4 Kits Live on GitHub Pages](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/)**
> **Winter Sale LIVE (`-40% OFF` `$2.99` Each / `$9.99` All-4 Bundle — Ends Dec 18)**: 🔥 **[Unlock All 4 Studio Packs on itch.io](https://itch.io/s/229641/winter-40-off-sale-999-4-kit-studio-bundle)**

This open-source **MIT-licensed code repository** provides drop-in **Ren'Py 8 GUI & interactive screen scripts** plus a **Godot 4 `AdaptiveAudioDucking` addon + UI theme templates** for our 4 commercial UI & Adaptive Audio starter packs. Test every button state, SFX, and **0.00ms 1.8kHz dialogue-ducking** BGM crossfade directly in your browser before grabbing the full retina PNG + lossless 48kHz WAV packs on [`honghongstudio.itch.io`](https://honghongstudio.itch.io)!

---

### 1. HEARTLINE OS — Ren'Py Phone Chat, Social Feed & Romance VN Kit (100% Zero AI)
- **Live Browser Preview**: [Play HEARTLINE OS Demo](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/demos/heartline-os/)
- **Full 104-File Pro Pack (`40% OFF $2.99`)**: [Get HEARTLINE OS on itch.io](https://honghongstudio.itch.io/heartline-os-renpy-phone-vn-ui-kit)
- **Pure MIT Code**: [`renpy/heartline_os/heartline_os_lite.rpy`](renpy/heartline_os/heartline_os_lite.rpy) + [`addons/honghong_adaptive_audio_ui/heartline_os_theme_template.tres`](addons/honghong_adaptive_audio_ui/heartline_os_theme_template.tres)
- **Includes**: Working scrollable SMS messenger (`heartline_phone_chat`), Social Post card (`heartline_social_post`), Affection Toast, 60 pure-vector 2x UI PNGs (Strawberry Milk, Sky Soda, Lavender Glass), 20 phone/romance WAV SFX, and 3 Rhodes Lo-Fi loops + 1.8kHz stems.

### 2. LOST SIGNAL VHS — Horror VCR, CRT & PSX Found-Footage Kit (100% Zero AI)
- **Live Browser Preview**: [Play LOST SIGNAL VHS Demo](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/demos/lost-signal-vhs/)
- **Full 103-File Pro Pack (`40% OFF $2.99`)**: [Get LOST SIGNAL VHS on itch.io](https://honghongstudio.itch.io/lost-signal-vhs-horror-ui-audio-kit)
- **Pure MIT Code**: [`renpy/lost_signal_vhs/lost_signal_vhs_kit_gui.rpy`](renpy/lost_signal_vhs/lost_signal_vhs_kit_gui.rpy) + [`addons/honghong_adaptive_audio_ui/lost_signal_vhs_theme_template.tres`](addons/honghong_adaptive_audio_ui/lost_signal_vhs_theme_template.tres)
- **Includes**: 60 2x Retina horror UI PNGs (Phosphor CRT Green, Camcorder REC Amber, Analog Tape Crimson), CRT dialogue & dossier panels, camcorder HUD, 20 analog VCR/Geiger WAV SFX, and 3 dread BGM loops + 1.8kHz stems.

### 3. COZY FROST (v1.1) — Pastel Cozy RPG & Visual Novel UI Kit
- **Live Browser Preview**: [Play COZY FROST Demo](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/demos/cozy-frost/)
- **Full Pro Pack (`40% OFF $2.99`)**: [Get COZY FROST on itch.io](https://honghongstudio.itch.io/cozy-frost-ui-audio-kit)
- **Pure MIT Code**: [`renpy/cozy_frost/cozy_frost_gui_lite.rpy`](renpy/cozy_frost/cozy_frost_gui_lite.rpy) + [`addons/honghong_adaptive_audio_ui/cozy_frost_theme_template.tres`](addons/honghong_adaptive_audio_ui/cozy_frost_theme_template.tres)
- **Includes**: Crash-free `say_window` + `choice_button` + top HUD overlay, 3 pastel themes (Cream Milk, Sage Matcha, Warm Peach), 60 2x UI PNGs, 20 tactile SFX, and 3 cafe BGM loops + 1.8kHz stems.

### 4. NEON BREACH (v2.0) — Cyberpunk 1080p Animated Menu & UI Kit
- **Live Browser Preview**: [Play NEON BREACH Demo](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/demos/neon-breach/)
- **Full Pro Pack (`40% OFF $2.99`)**: [Get NEON BREACH on itch.io](https://honghongstudio.itch.io/neon-breach-cyberpunk-ui-audio-kit)
- **Pure MIT Code**: [`renpy/neon_breach/neon_breach_lite.rpy`](renpy/neon_breach/neon_breach_lite.rpy) + [`addons/honghong_adaptive_audio_ui/neon_breach_theme_template.tres`](addons/honghong_adaptive_audio_ui/neon_breach_theme_template.tres)
- **Includes**: Seamless 1080p cyber-rain main menu video loop + static fallback, 3 cyber palettes (Cyan Netrunner, Amber Corp, Crimson Breach), 60 2x UI PNGs, 24 sci-fi WAV SFX, and 3 synth/ambient loops + 1.8kHz stems.

---

## Quick Start: 0.00ms Dialogue Audio Ducking (Godot 4 & Ren'Py 8)

### Godot 4.x (`addons/honghong_adaptive_audio_ui/`)
Copy `addons/honghong_adaptive_audio_ui/` into your project's `res://addons/`, enable **Honghong Adaptive 1.8kHz Audio Ducking** in **Project Settings -> Plugins**, and drive sample-locked main <-> soft stem transitions:
```gdscript
# Preload any of the 4 theme templates (HeartlineOS / LostSignalVHS / CozyFrost / NeonBreach)
# and crossfade seamlessly when dialogue opens/closes:
@onready var duck_ctl := AdaptiveAudioDucking.new()
```
Full source: [`addons/honghong_adaptive_audio_ui/AdaptiveAudioDucking.gd`](addons/honghong_adaptive_audio_ui/AdaptiveAudioDucking.gd).

### Ren'Py 8 (`renpy/`)
Drop any `.rpy` template from `renpy/` alongside the matching Pro asset folder (`HeartlineOS_Pro/`, `LostSignalVHS_Pro/`, `CozyFrost_Pro/`, or `NeonBreach_Pro/`) into your project's `game/` folder:
```renpy
$ cozy_frost_play_bgm("01_Morning_Matcha_Cafe")
$ cozy_frost_set_ducking(True)   # Smoothly ducks 1.8kHz presence for crisp voice/text clarity!
```

---

## Pure-Code MIT Repo vs. Full Commercial Asset Packs

| Tier | Engine Code (`addons/` + `renpy/`) | UI Textures (60–88 2x PNGs) | Tactile SFX (48kHz WAV) | Seamless BGM + 1.8kHz Stems |
|---|---|---|---|---|
| **GitHub MIT Code Repo** (This Repo) | Full MIT `.rpy` screens + Godot 4 addon & `.tres` templates | Browser HTML5 Previews | Interactive Web Audio Preview | Previewed live in browser |
| **Single Pro Complete Pack** ([**40% OFF $2.99 on itch.io**](https://itch.io/s/229641/winter-40-off-sale-999-4-kit-studio-bundle)) | Included | All 60 2x Retina PNGs + 24 Icons | Full 20–24 WAV SFX | 3 Loops (WAV/OGG/MP3) + 3 Ducking Stems + Commercial License |
| **All-4 Studio Bundle** ([**$9.99 Bundle**](https://itch.io/s/229641/winter-40-off-sale-999-4-kit-studio-bundle)) | All 4 Templates | **240 2x Retina PNGs (Incl. 2x Zero AI)** | **84 Commercial WAV SFX** | **12 Seamless Loops + 12 Ducking Stems (Save 50%)** |
