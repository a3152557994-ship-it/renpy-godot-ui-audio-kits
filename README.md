# Ren'Py 8 & Godot 4 UI + Adaptive 1.8kHz Audio Starter Kits 🎮

> **No-Download Browser Live Playgrounds (Mobile + Desktop)**: 👉 **[Try All 3 Kits Live on GitHub Pages](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/)**

Stop letting default gray engine placeholder buttons ruin months of hard work on your visual novel, otome, or indie RPG! This open-source repository gives you **MIT-licensed starter templates, a crash-free Ren'Py 8 Phone SMS Chat screen, and a Godot 4 `AdaptiveAudioDucking` addon** ready to drop into your game in under 5 minutes.

---

## 🔥 Live Kits & Before/After Previews

### 1. HEARTLINE OS — Ren'Py Phone Chat, Social Feed & Romance VN Kit (100% Zero AI)
![HEARTLINE OS Before vs After](docs/assets/heartline-os-before-after.png)
- **Live Browser Demo**: [Play HEARTLINE OS Live](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/demos/heartline-os/)
- **Full 89-Asset Pro Pack (40% OFF $2.99 + Free Demo)**: [Get HEARTLINE OS on itch.io](https://a3152557994-ship-it.itch.io/heartline-os-renpy-phone-vn-ui-kit)

### 2. COZY FROST v1.1 — Cozy RPG & Visual Novel Frosted UI + Audio Kit
![COZY FROST Before vs After](docs/assets/cozy-frost-before-after.png)
- **Live Browser Demo**: [Play COZY FROST Live](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/demos/cozy-frost/)
- **Full 89-Asset Pro Pack (40% OFF $2.99 + Free Demo)**: [Get COZY FROST on itch.io](https://a3152557994-ship-it.itch.io/cozy-frost-ui-audio-kit)

### 3. NEON BREACH v2.0 — Cyberpunk Animated Main Menu & Sci-Fi UI Kit
![NEON BREACH Before vs After](docs/assets/neon-breach-before-after.png)
- **Live Browser Demo**: [Play NEON BREACH Live](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/demos/neon-breach/)
- **Full 89-Asset Pro Pack (40% OFF $2.99 + Free Demo)**: [Get NEON BREACH on itch.io](https://a3152557994-ship-it.itch.io/neon-breach-cyberpunk-ui-audio-kit)

---

## ⚡ 3-Line Ren'Py 8 & Godot 4 Quickstart

### Ren'Py 8 (`game/`)
Copy any folder inside [`renpy/`](renpy/) into your Ren'Py project's `game/` folder — uses genuine `init offset = 2`, `style say_window`, `choice_button`, and sample-locked `synchro_start=True` 1.8kHz dialogue ducking:
```python
$ heartlineos_play_bgm("01_Rooftop_Bell_Sunset")
$ heartlineos_set_ducking(True)  # Smooth 0.00ms crossfade for reading!
call screen heartline_phone_chat("REN", "Online • Rooftop", 84, [("them", "See you on the roof?")], [("On my way! (+5 ♥)", "go")])
```

### Godot 4 (`addons/honghong_adaptive_audio_ui/`)
Copy [`addons/honghong_adaptive_audio_ui/`](addons/honghong_adaptive_audio_ui/) into your Godot project, enable the plugin in **Project Settings → Plugins**, and toggle dialogue ducking anytime:
```gdscript
$AdaptiveAudioDucking.set_dialogue_ducking(true) # Zero phase-drift 1.8kHz soft stem
```

---

## 💎 Full Commercial Pro Packs vs. Free MIT Starter Repo

| Edition | UI PNGs (3 Color Themes) | Tactile 48kHz SFX | Seamless BGM + 1.8kHz Stems | License & Support |
|---|---|---|---|---|
| **GitHub MIT Starter** (This Repo) | Starter sample buttons & boxes | 2–8 starter WAVs | 1 compressed starter loop | Free MIT code + sample preview |
| **Pro Complete Pack** ([**40% OFF $2.99 on itch.io**](https://itch.io/s/222281/creator-day-black-friday-2026)) | **All 60+ 2x Retina UI PNGs** (3 colorways × 4 states + 24 icons) | **All 20 48kHz stereo WAVs** | **All 3 WAV + OGG + MP3 loops + 3 `Dialogue_Soft` stems** | Unlimited commercial Steam/itch rights + Free Lite try-before-buy + 24h engine fix |
| **All-Access Studio Bundle** | **Unlock all 3 Pro Packs (`$8.97` Sale)** | **All 60 SFX** | **All 9 BGM + 9 Stems** | Early buyers unlock upcoming Zero-AI kits at massive savings! |
