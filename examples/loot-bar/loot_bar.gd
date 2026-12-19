extends HBoxContainer
# Copy icons_64 from your pack to res://icons_64/ before running.
# First chest uses free icons. Full rows need the matching paid PNGs.
func _ready() -> void:
    var paths := [
        "res://icons_64/01_potions_elixirs_01.png", # Free
        "res://icons_64/02_melee_blades_01.png", # Free
        "res://icons_64/08_loot_chests_coins_keys_01.png", # Free
        "res://icons_64/08_loot_chests_coins_keys_03.png", # Free
        "res://icons_64/10_food_campsite_supplies_01.png", # Free
    ]
    for path in paths:
        if not ResourceLoader.exists(path):
            push_warning("Missing PNG: " + path)
            continue
        var slot := TextureRect.new()
        slot.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
        slot.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
        slot.custom_minimum_size = Vector2(48, 48)
        slot.tooltip_text = path.get_file()
        slot.texture = load(path)
        add_child(slot)
