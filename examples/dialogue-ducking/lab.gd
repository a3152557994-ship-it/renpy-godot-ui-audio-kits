extends Control
## Set music in the Inspector or use the built-in test tone.
@export var music: AudioStream
var player := AudioStreamPlayer.new()
var fade: Tween
var speaking := false
var button := Button.new()
var meter: Label
var line: Label
var amount := HSlider.new()
var play := Button.new()
var column := VBoxContainer.new()

func tone() -> AudioStreamWAV:
    var wav := AudioStreamWAV.new()
    wav.mix_rate = 22050
    wav.format = AudioStreamWAV.FORMAT_16_BITS
    wav.loop_mode = AudioStreamWAV.LOOP_FORWARD
    wav.loop_end = wav.mix_rate
    var bytes := PackedByteArray()
    bytes.resize(wav.mix_rate * 2)
    for i in wav.mix_rate:
        bytes.encode_s16(2 * i, int(5000 * sin(TAU * 330 * i / wav.mix_rate)))
    wav.data = bytes
    return wav

func text_row(value: String, size: int, color: Color) -> Label:
    var label := Label.new()
    label.text = value
    label.add_theme_font_size_override("font_size", size)
    label.add_theme_color_override("font_color", color)
    column.add_child(label)
    return label

func _ready() -> void:
    var bg := ColorRect.new()
    bg.color = Color("12282c")
    bg.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
    add_child(bg)
    add_child(column)
    column.position = Vector2(60, 36)
    column.custom_minimum_size.x = 760
    column.add_theme_constant_override("separation", 14)
    text_row("HONGHONG STUDIO     /     GODOT 4     /     AUDIO LAB", 16, Color("ffcf87"))
    text_row("Make room for dialogue", 38, Color("fff7e6"))
    text_row("Play the sound. Read the line aloud. Adjust the drop until every word is clear.", 18, Color("ccdfda"))
    line = text_row("", 24, Color("ffcf87"))
    for b in [play, button]:
        column.add_child(b)
        b.custom_minimum_size.y = 54
        b.add_theme_font_size_override("font_size", 19)
    meter = text_row("", 19, Color("a5f3ca"))
    amount.max_value = 24
    amount.step = 1
    amount.value = 9
    amount.custom_minimum_size.y = 36
    column.add_child(amount)
    text_row("Source  /  " + ("Your audio" if music else "330 Hz test tone   ·   Assign Music on the root node to hear your track."), 16, Color("ccdfda"))
    add_child(player)
    player.stream = music if music else tone()
    play.text = "Play sound"
    play.pressed.connect(toggle_play)
    player.finished.connect(func(): play.text = "Play sound")
    button.pressed.connect(toggle_dialogue)
    amount.value_changed.connect(func(_value): update_mix())
    update_mix()

func toggle_play() -> void:
    if player.playing:
        player.stop()
    else:
        player.play()
    play.text = "Stop sound" if player.playing else "Play sound"

func toggle_dialogue() -> void:
    speaking = not speaking
    update_mix()

func update_mix() -> void:
    line.text = "“One hot chocolate for the last train, please.”" if speaking else "The café is quiet. Snow gathers on the platform."
    button.text = "End dialogue" if speaking else "Start dialogue"
    var target := -6.0 - (amount.value if speaking else 0.0)
    meter.text = "Dialogue drop   %d dB      /      Player target   %d dB" % [amount.value, target]
    if fade:
        fade.kill()
    if not player.playing:
        player.volume_db = target
        return
    fade = create_tween()
    fade.tween_property(player, "volume_db", target, 0.22)
