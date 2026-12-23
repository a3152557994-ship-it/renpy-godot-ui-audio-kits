# Closing Shift · one order, one coin

A standalone, keyboard-friendly Godot 4 example for café games and visual novels. The customer asks for a drink. Show how much powder is in the cup, tell the player whether the recipe is right and stop a second tap from paying twice.

[Try the browser version](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/closing-shift/?via=shiftgh) · [Download the Godot project](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/ClosingShift-Godot.zip)

## Run it

1. Unzip the project. In Godot, import the file named `project.godot` in this folder and press F5. The sample runs offline with standard widgets. No add-on, purchase or account is required.
2. Use left and right to select three scoops. Press Tab to move to **Serve matcha**, then press Enter. Try to serve twice. Reset the ticket to unlock the slider again.
3. Edit `TARGET` in [shift.gd](ClosingShift/shift.gd) to an integer from 1 through 5. Run the scene again. Both the dialogue and the target quantity use this value.

## Reuse a part

- **Recipe.** The slider steps by one. Its value drives the progress bar. Only an exact match enables the button. At five scoops the bar is full but a three-scoop recipe is wrong.
- **Duplicate input.** Check the ticket and dose in `complete_order()` before awarding the coin. The example resets the current ticket only. A persistent wallet belongs outside this scene.
- **Theme.** [controls.gd](ClosingShift/controls.gd) builds a local theme. Optional artwork missing? The controls remain usable. See [the integration guide](README.txt) for how to use them in another scene or attach existing art.

Tested in Godot 4.7.2. This project contains AI-assisted code and writing. It has no built-in analytics, external calls or paid images. The web example uses separate art. The [MIT license](LICENSE) covers this example. Keep that notice when redistributing it.
