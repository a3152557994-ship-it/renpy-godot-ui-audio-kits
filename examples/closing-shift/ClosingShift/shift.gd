extends Control
## Closing Shift · isolated UI example for The Last Tram. No autoload or global class.
## Change the recipe here. The same order is playable without the optional artwork.
const TARGET = 3
const CUPS = 5
var kit = preload("res://ClosingShift/controls.gd").new()
var meter := ProgressBar.new()
var dose := HSlider.new()
var serve := Button.new()
var again := Button.new()
var note := Label.new()
var ticket := Label.new()
var amount := Label.new()
var status := Label.new()
var sales := 0
var missing := 0

func place(widget:Control, x:int,y:int,w:int,h:int) -> void:
    add_child(widget)
    widget.position = Vector2(x,y)
    widget.size = Vector2(w,h)

func label(node:Label, txt:String,x:int,y:int,w:int,font:int,ink:String="442b21") -> void:
    node.text = txt
    node.add_theme_font_size_override("font_size",font)
    node.add_theme_color_override("font_color",Color(ink))
    place(node,x,y,w,font+14)

func _ready():
    theme = kit.skin()
    missing = kit.missing
    status.text = kit.status
    var bg := ColorRect.new()
    bg.color = Color("fcf1dc")
    place(bg,0,0,1280,720)
    if not missing:
        var cup := TextureRect.new()
        cup.texture = kit.assets.icon_coffee
        place(cup,920,108,128,128)
    label(status,status.text,210,54,760,20,"546043")
    label(ticket,"Ticket 01",905,54,280,20)
    label(Label.new(),"One for the last tram",210,103,710,50)
    label(Label.new(),"“%d scoops of matcha, please. One for each stop home.”" % TARGET,210,183,880,26)
    label(amount,"",210,262,880,24)
    dose.max_value = CUPS
    dose.step = 1
    dose.focus_mode = Control.FOCUS_ALL
    dose.add_theme_stylebox_override("focus",kit.outline())
    place(dose,210,307,860,72)
    meter.max_value = CUPS
    meter.show_percentage = false
    place(meter,210,392,860,56)
    label(note,"",210,467,920,23,"475738")
    for btn in [serve,again]:
        btn.add_theme_font_size_override("font_size",24)
        btn.add_theme_stylebox_override("focus",kit.outline())
    serve.text = "Serve matcha"
    again.text = "Reset ticket"
    place(serve,210,532,464,110)
    place(again,690,532,380,110)
    dose.value_changed.connect(update_dose)
    serve.pressed.connect(complete_order)
    again.pressed.connect(reset_ticket)
    reset_ticket()

func update_dose(value:float):
    if sales:return
    meter.value = value
    amount.text = "Matcha   %d / %d" % [int(value),CUPS]
    serve.disabled = int(value)!=TARGET
    note.text = "Ready. Serve the cup." if not serve.disabled else ("A little less." if value>TARGET else "Drag or use the arrow keys to add matcha.")

func complete_order():
    if sales or dose.value != TARGET:return
    sales = 1
    dose.editable = false
    serve.disabled = true
    ticket.text = "Paid   +1 coin"
    note.text = "She warms her hands around the cup. The tram bell rings."
    again.grab_focus()

func reset_ticket():
    sales = 0
    dose.editable = true
    ticket.text = "Ticket 01"
    dose.value = 0
    update_dose(0)
    dose.grab_focus()
