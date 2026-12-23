CLOSING SHIFT  /  Godot 4.7.2  /  free example
1. Import project.godot in Godot 4 and press F5. To use as an add-on instead, in a copy of The Last Tram project, put ClosingShift next to project.godot. Open ClosingShift/closing_shift.tscn and run the current scene (F6). F5 still plays the original story. Use a 1280 x 720 design viewport. This scene starts a separate ticket. No prior coin is needed or saved.
2. Slide to 3, serve once, then reset. BASIC is fully playable. The free Last Tram project contains no full paid skin. No account or network is needed here.
3. Optional for existing Cozy Frost v1.1 or v1.1.1 owners. Copy only CozyFrost_Pro/UI into res://CozyFrost_Pro/UI. Wait for import. Run F6 again and check for UI loaded. Missing art falls back to BASIC. Do not overwrite existing edits. Older Cozy Frost v1.1 and Pixel Harvest Lite shared an audio helper name. v1.1.1 resolves that conflict. No Godot audio template is needed here.
4. Edit TARGET (integer 1 to 5) in shift.gd to change the order. This is one UI example, not an inventory, payment or save system. Remove the ClosingShift folder to undo the add-on. Leave shared art used by other scenes in place.
MIT code, see LICENSE. AI-assisted code and copy. No paid artwork included. Existing media licenses remain unchanged.

Reuse controls without the order scene (optional)
On a new Control in a scratch project, add a Button, HSlider and ProgressBar. Keep the ClosingShift folder at the root. Use this script on that parent only:

extends Control
func _ready():
    var kit = preload("res://ClosingShift/controls.gd").new()
    theme = kit.skin()
    print(kit.status)

This sets the local theme, not the project default. Keep the slider at least 72 px high, bar 56 px and button 110 px. If you only want the controls, keep controls.gd and the UI folder. To revert, remove the test script before removing its dependency. Some controls in your project may have their own theme overrides. Inspect them if the look does not change.
