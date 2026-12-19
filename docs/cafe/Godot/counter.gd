extends Control

# Change the two orders and replies here.
const ORDERS = ["Matcha", "Peach tea"]
const REPLIES = [
    "Foam on my nose? My sister used to call that a snow moustache.",
    "She packed peaches for every trip. I think I’ll take the long way home."
]
const BELL = preload("res://media/bell.wav")
const TAP = preload("res://media/tap.wav")
const TIP = preload("res://media/tip.wav")
const NORMAL_DB = -4.0
const TALK_DB = -14.0
var coins := 0
var step := 0
var silent := false
var music := AudioStreamPlayer.new()
var effect := AudioStreamPlayer.new()
var buttons := HBoxContainer.new()
var speaker := Label.new()
var line := Label.new()
var wallet := Label.new()
var mute := Button.new()
var fade: Tween

func panel(rect: Rect2):
    var box := ColorRect.new()
    box.color = Color("2b1a18ef")
    box.position = rect.position
    box.size = rect.size
    add_child(box)

func caption(node: Label, pos: Vector2, width: int, font: int):
    node.position = pos
    node.size.x = width
    node.add_theme_font_size_override("font_size", font)
    node.add_theme_color_override("font_color", Color("ffcf98"))
    add_child(node)

func _ready():
    var room := TextureRect.new()
    room.texture = preload("res://media/room.jpg")
    room.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
    room.size = Vector2(1280,720)
    add_child(room)
    panel(Rect2(48,40,390,64))
    panel(Rect2(940,40,292,64))
    panel(Rect2(112,410,1056,270))
    var sign := Label.new()
    caption(sign, Vector2(74,56),340,23)
    sign.text = "THE LAST TRAM   /   11:48 PM"
    caption(wallet, Vector2(958,56),120,22)
    mute.position = Vector2(1080,46)
    mute.size = Vector2(140,52)
    mute.add_theme_font_size_override("font_size",20)
    mute.text = "Sound on"
    mute.pressed.connect(toggle)
    add_child(mute)
    caption(speaker,Vector2(152,435),963,22)
    caption(line,Vector2(152,478),963,29)
    line.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
    line.add_theme_color_override("font_color",Color("fff8ef"))
    buttons.position = Vector2(144,576)
    buttons.add_theme_constant_override("separation",20)
    add_child(buttons)
    music.stream = preload("res://media/rain.ogg")
    music.stream.loop = true
    music.volume_db = NORMAL_DB
    add_child(music)
    add_child(effect)
    reset()

func toggle():
    silent = not silent
    mute.text = "Sound off" if silent else "Sound on"
    effect.volume_db = -80.0 if silent else 0.0
    mix()

func mix():
    if fade:
        fade.kill()
    var db := TALK_DB if step == 2 or step == 3 else NORMAL_DB
    fade = create_tween()
    fade.tween_property(music, "volume_db", -80.0 if silent else db, 0.23)

func reset():
    music.stop()
    coins = 0
    show_line(0,"CLOSING TIME","You’re stacking the chairs when someone taps on the glass.",["Open the door"])

func show_line(next: int, who: String, sentence: String, actions: Array):
    step = next
    wallet.text = "Coins   %d" % coins
    speaker.text = who
    line.text = sentence
    for old in buttons.get_children():
        buttons.remove_child(old)
        old.queue_free()
    for i in actions.size():
        var b := Button.new()
        b.text = actions[i]
        b.custom_minimum_size = Vector2(312,82)
        b.add_theme_font_size_override("font_size",24)
        for state in ["normal","pressed","hover","hover_pressed","focus"]:
            var skin := StyleBoxTexture.new()
            skin.texture = preload("res://media/button.png") if state == "normal" else preload("res://media/focus.png")
            b.add_theme_stylebox_override(state, skin)
        for color in ["font_color","font_pressed_color","font_hover_color","font_hover_pressed_color","font_focus_color"]:
            b.add_theme_color_override(color,Color("412321"))
        b.pressed.connect(choose.bind(step,i))
        buttons.add_child(b)
    buttons.get_child(0).grab_focus()
    mix()

func choose(expected: int, index: int):
    # A stale event cannot pay twice.
    if expected != step:
        return
    match step:
        0:
            music.play()
            effect.stream = BELL
            show_line(1,"A GUEST ARRIVES","A woman steps inside, shaking rain off two tram tickets.",["Greet her"])
        1:
            effect.stream = TAP
            show_line(2,"MINA","My sister’s on the last tram. Could you make me something that tastes like home?",ORDERS)
        2:
            effect.stream = TAP
            show_line(3,"MINA   /   "+ORDERS[index].to_upper(), REPLIES[index], ["Take payment"])
        3:
            coins += 1
            effect.stream = TIP
            show_line(4,"PAID   /   +1 COIN","Two sisters wave from the tram. The last cup is still warm.",["Play again"])
        4:
            reset()
            return
    effect.play()
