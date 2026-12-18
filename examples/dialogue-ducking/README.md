# Godot 4 dialogue ducking lab

Import project.godot and run lab.tscn in a separate project. Start at low device volume. Play the quiet test tone, start dialogue and change the slider. A positive drop lowers only this player. Try ending the line and starting another before the fade ends. A new transition cancels the last one.

To use your own music, copy a licensed clip into the project, select DialogueLab and drag the imported stream into Music in the Inspector. Replay after the clip ends. The example uses a single AudioStreamPlayer and a 220 ms volume fade. It needs no plugin, voice recording or paid files. A softer instrumental mix can be useful when lowering the whole track loses too much detail.

[Listen with dialogue](https://studio.yanjiusuo.ltd/winter-listen) · [Try a café menu](https://a3152557994-ship-it.github.io/renpy-godot-ui-audio-kits/demos/cozy-frost/)

Code and example line created with AI assistance. Tested in Godot 4.7.2 headless mode. The license covers the sample code. You supply any additional media and its permissions.
