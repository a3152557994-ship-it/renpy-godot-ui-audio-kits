# Lite screens for Ren’Py 8

[Download all three scripts](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/RenPy-Lite-Screens.zip) or copy just one .rpy into game/. Inside an existing label, call the screen, then use _return to get the selected string. A text button works without images or sound. These screens leave your styles, music and other screens alone. Optional art and sound load from the matching inner folder directly inside game/. Do not copy the whole repository into a game.

Existing users of the old mislabeled files can find the unchanged originals in pro-reference. Those require separately licensed Pro assets. To keep a previous integration, use the matching original with its .txt extension removed, or keep your installed version. Lite uses new screen names and does not provide Pro helpers. The farm, relic and VHS scripts elsewhere in this folder and the Godot themes in addons are Pro templates.

- `call screen cozy_frost_lite()` → Matcha / Peach tea. Optional `game/CozyFrost_Lite_Free/`.
- `call screen heartline_os_lite()` → On my way / Wait for me. Optional `game/HeartlineOS_Lite_Free/`.
- `call screen neon_breach_lite()` → Sky bridge / Tunnel. Optional `game/NeonBreach_Lite_Free/`.

For Heartline in the free UI starter, use the inner HeartlineOS_Lite_Free folder. For Pixel Harvest use the inner PixelHarvest_Lite_Free folder once. Its own Ren’Py file already loads recursively. Do not copy a second .rpy from Engine_Templates.

New samples use AI-assisted code. No artwork or audio is included in this scripts-only ZIP.
