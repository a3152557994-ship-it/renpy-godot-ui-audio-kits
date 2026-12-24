# Game UI and audio examples for Godot 4 and Ren’Py 8

[Try six interactive scenes](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/) · [Build a working Godot button](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/tutorial.html) · [Download free UI samples](https://honghongstudio.itch.io/free-zero-ai-ui-starter-godot-renpy)

## Snowlight · free looping snow for Godot 4 and other 2D engines

[**Preview snowfall at the inn**](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/snowlight/) · [Download the free ZIP](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/snowlight/Snowlight-Free-Snow-Godot4-v1.zip)

Add a four-second snowfall to a holiday jam or winter scene. Import the sample project or slice the transparent PNG into **8 columns × 6 rows** and play frames 0–47 at 12 fps. Commercial games are covered by the [Snowlight license](docs/snowlight/LICENSE.txt). AI-assisted code and procedural graphics. The preview backdrop stays on the web.

## Keep the music soft until the last choice closes

In a winter inn, the keeper says “You made it back.” A choice panel opens before the last word ends. The line closes first. If it restores the music on its own, the score swells while the player is still choosing.

[Compare the same 18 seconds in both mixes](https://studio.yanjiusuo.ltd/winter-listen?via=ghmix#inn). Press **Play**, read the line, then switch to **Dialogue mix** without restarting. You can try your own voice locally. The preview uses AI-assisted music and art. The three full demo tracks are for testing, and the separate paid pack licenses the full songs for release.

In Godot 4, save [dialogue_hold.gd](docs/dialogue_hold.gd) at the project root. Give each line or panel a ticket. Connect the signal once to a child named Music running [winter_mix.gd](docs/winter_mix.gd). You can also connect your own volume control. Both scripts are free under the MIT license and work with your own audio.

```gdscript
extends Node

var hold = preload("res://dialogue_hold.gd").new()

func _ready() -> void:
    hold.speaking_changed.connect($Music.set_dialogue)

    # A quick check. Move each call into the matching UI event in your game.
    var line = hold.begin()
    var choices = hold.begin()
    hold.finish(line)     # The choice panel is still open.
    hold.finish(choices)  # Only now does the standard mix return.
```

Call `hold.reset()` on skip-all or scene exit. A late callback for the old line cannot close a new line. In Godot 4.7.2 the silent test emitted just one on/off pair for overlapping panels, including a duplicate close. This checks event order, not the mix on your speakers. AI-assisted example.

## Closing Shift · a café order in Godot 4

[**Play one order**](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/closing-shift/?via=shiftgh) · [Open the scripts](examples/closing-shift) · [Get the standalone project](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/ClosingShift-Godot.zip)

![Recipe diagram. At two scoops the button stays locked, at three you can serve, at five the order is too strong.](docs/closing-shift/recipe.png)

Try to serve twice. The button checks the recipe before paying out a single coin. Set your own target in [shift.gd](examples/closing-shift/ClosingShift/shift.gd) or borrow just the slider and meter for a crafting scene.

The project runs offline with built-in controls. The web preview uses separate art. MIT example code, AI-assisted code and writing.

## The Last Tram · a free café scene for Ren’Py 8 and Godot 4

[Play in your browser](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/cafe/) · [Get both editable projects](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/Last-Tram-Cafe.zip) · [Change the dialogue](docs/cafe/README.txt)

Open the door for one last customer. Serve matcha or peach tea, hear the music fade under her reply and collect a coin. The ZIP works on its own. The example uses one music loop with a volume change. [Cozy Frost](https://honghongstudio.itch.io/cozy-frost-ui-audio-kit) adds separate dialogue mixes and more UI. AI-assisted story, code, music and background. The new sample’s [media license](docs/cafe/game/media/LICENSE.txt) is separate from its [code license](docs/cafe/CODE-LICENSE.txt).

## Switch between two music mixes without restarting

[Godot setup and diagram](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/winter-mix.html) · [MIT script](docs/winter_mix.gd) · [Listen to the inn scene](https://studio.yanjiusuo.ltd/winter-listen?via=ghmix#inn)

Use two aligned exports of the same track. The script fades between them when a dialogue line starts or ends. Tested with Godot 4.7.2. Audio is separate.

## Three free Ren’Py choice screens

[Download the script ZIP](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/RenPy-Lite-Screens.zip) · [Calls and upgrade notes](renpy/README.md)

Try a café order, a phone reply or a cyber route. Copy one Lite .rpy into game/ and call its screen. It works without any asset folder. Matching Lite buttons and click sounds are optional. Older files with these names required Pro. Keep the original if your project uses its global styles or helpers.

## A five-slot RPG inventory row in Godot 4

[Choose five rewards in the loot bar builder](https://studio.yanjiusuo.ltd/arcane-relics-preview) · [View the GDScript](examples/loot-bar/loot_bar.gd) · [Get the free PNGs](https://honghongstudio.itch.io/free-40-transparent-rpg-cyber-icons)

1. Start a blank scene with an **HBoxContainer** root. Copy the unzipped `icons_64` folder to the project root. The first potion should be at `res://icons_64/01_potions_elixirs_01.png`.
2. Attach `loot_bar.gd` to that empty container and run the scene. You should see a vial, sword, chest, coins and food. The five slots have a 48 px minimum. Hover over a reward to find its file.
3. To swap an item, start with **First chest**, remove a reward and select another from **Free 40**. Download your revised script and attach it in a test scene. A missing file prints its path in the Godot debugger.

The script contains no images. The 40 free designs and the 200 additional designs in the full pack use AI-assisted artwork. Use the license supplied with the icons. Only the extra designs require the paid pack.

## Godot 4 dialogue ducking without an audio plugin

[Try the volume fade in your browser](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/dialogue-ducking.html) · [Download the standalone Godot project](docs/DialogueDucking-Godot4.zip) · [Read the GDScript](examples/dialogue-ducking/lab.gd)

Open the small project separately. Press Play sound, then Start dialogue. The slider changes the music level without restarting playback. A generated test tone is built in. No purchased art or audio is required. The six theme templates below use separate asset folders.

## Start with a single scene

Each preview has two choices, short feedback sounds and two versions of a music excerpt. The full kits have individual assets for use in your own project. Check the product pages for current prices and license terms.

- [Cozy Frost](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/demos/cozy-frost/) — Pick a drink. Hear the cup and confirmation sounds, then compare two café music mixes. [Full kit](https://honghongstudio.itch.io/cozy-frost-ui-audio-kit)
- [Pixel Harvest](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/demos/pixel-harvest/) — Harvest a turnip or open the shop. Try the same controls with a pixel-art palette. [Full kit](https://honghongstudio.itch.io/pixel-harvest-farming-rpg-ui-audio-kit)
- [Heartline OS](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/demos/heartline-os/) — Reply to an invitation. Preview pastel buttons and the send sound for a phone scene. [Full kit](https://honghongstudio.itch.io/heartline-os-renpy-phone-vn-ui-kit)
- [Obsidian Relic](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/demos/obsidian-relic/) — Choose a key or a potion from a merchant. Hear how a rune confirmation changes the mood. [Full kit](https://honghongstudio.itch.io/obsidian-relic-dark-fantasy-rpg-ui-audio-kit)
- [Lost Signal VHS](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/demos/lost-signal-vhs/) — Play a mystery tape or eject it. Listen for the difference between the two actions. [Full kit](https://honghongstudio.itch.io/lost-signal-vhs-horror-ui-audio-kit)
- [Neon Breach](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/demos/neon-breach/) — Choose a route through the city. Test a terminal menu against a synth track. [Full kit](https://honghongstudio.itch.io/neon-breach-cyberpunk-ui-audio-kit)

[Compare Winter Hearth music with your own voice clip](https://studio.yanjiusuo.ltd/winter-listen?via=ghmix#inn) · [Full music pack](https://honghongstudio.itch.io/winter-hearth-christmas-music-pack)

## Integrating the files

- Start with a copy of your project. The [Godot themes](addons/honghong_adaptive_audio_ui/) and non-Lite [Ren’Py templates](renpy/) expect their matching Pro folders. Import only the theme you own.
- For the free farm sample, copy the inner \`PixelHarvest_Lite_Free\` folder to the project root. Use its matching theme instead of pointing a Pro template at Lite images.
- The Lite and Pro farm kits and Cozy Frost v1.1 share an audio helper class. When combining kits keep a single copy of the declaration \`CozyFrostAdaptiveAudio\`. Preserve references in existing projects. Other scripts can have the same filename and different classes.
- The browser examples are previews. They do not ship the game logic for a shop or inventory. Browser code and sample dialogue use AI assistance. Check each product’s separate disclosure before using it for a jam.

## License and support

[License](LICENSE) covers the indicated engine code and Lite materials. See the license supplied with your download for media usage. Existing license grants are unchanged. For help, share the engine version, relevant filename and a short reproduction without passwords or purchase links.

[Follow the studio](https://honghongstudio.itch.io/) for tested integration notes and new scenes.
