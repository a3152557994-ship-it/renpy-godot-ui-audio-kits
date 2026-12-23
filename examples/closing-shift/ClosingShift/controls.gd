extends RefCounted
## No global registration. Works with the nine original UI files only.
const ART = "res://CozyFrost_Pro/UI/"
const PARTS = ["Controls/slider_track","Controls/slider_knob","Controls/bar_frame","Controls/bar_fill_matcha","Buttons/btn_matcha_normal","Buttons/btn_matcha_hover","Buttons/btn_matcha_pressed","Buttons/btn_matcha_disabled","Icons/icon_coffee"]
var assets = {}
var missing := 0
var status := ""

func frame(tex:Texture2D, x:int, y:int) -> StyleBoxTexture:
    var box := StyleBoxTexture.new()
    box.texture = tex
    box.texture_margin_left=x
    box.texture_margin_right=x
    box.texture_margin_top=y
    box.texture_margin_bottom=y
    box.set_content_margin_all(0)
    return box

func outline() -> StyleBoxFlat:
    var box := StyleBoxFlat.new()
    box.draw_center = false
    box.border_color = Color("a63e1e")
    box.set_border_width_all(3)
    box.set_corner_radius_all(12)
    box.set_content_margin_all(0)
    return box

func skin() -> Theme:
    missing = 0
    assets.clear()
    var t := Theme.new()
    for part in PARTS:
        var file = ART+part+".png"
        if ResourceLoader.exists(file):
            assets[part.get_file()] = load(file)
        else:
            missing += 1
    if missing:
        status = "BASIC   /   Standard controls" if missing==PARTS.size() else "BASIC   /   Check UI folder · %d missing" % missing
        return t
    status = "COZY FROST   /   UI loaded"
    var track := frame(assets.slider_track,24,22)
    t.set_stylebox("slider","HSlider",track)
    var filled := StyleBoxFlat.new()
    filled.bg_color = Color("55744a")
    filled.set_corner_radius_all(8)
    filled.expand_margin_top = -13
    filled.expand_margin_bottom = -13
    filled.expand_margin_left = -10
    for key in ["grabber_area","grabber_area_highlight"]:
        t.set_stylebox(key,"HSlider",filled)
    for key in ["grabber","grabber_highlight","grabber_disabled"]:
        t.set_icon(key,"HSlider",assets.slider_knob)
    t.set_stylebox("background","ProgressBar",frame(assets.bar_frame,32,28))
    var fill := frame(assets.bar_fill_matcha,16,14)
    fill.expand_margin_left=-12
    fill.expand_margin_right=-12
    fill.expand_margin_top=-14
    fill.expand_margin_bottom=-14
    t.set_stylebox("fill","ProgressBar",fill)
    for state in ["normal","hover","pressed","disabled"]:
        t.set_stylebox(state,"Button",frame(assets["btn_matcha_"+state],48,40))
    for key in ["font_color","font_pressed_color","font_hover_color","font_focus_color","font_disabled_color","font_hover_pressed_color"]:
        t.set_color(key,"Button",Color("38271e"))
    return t
