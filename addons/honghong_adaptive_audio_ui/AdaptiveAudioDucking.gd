extends Node
class_name CozyFrostAdaptiveAudio
## Sample-aligned Main <-> 1.8kHz Dialogue_Soft stem crossfader for Godot 4.
## Attach to any Node, assign main_stream and duck_stream (matching loop files),
## and call set_dialogue_ducking(true/false) when opening dialogue boxes or menus.

@export var main_stream: AudioStream
@export var duck_stream: AudioStream
@export var crossfade_seconds: float = 0.22
@export var base_volume_db: float = -3.0

var _main_player: AudioStreamPlayer
var _duck_player: AudioStreamPlayer
var _is_ducked: bool = false
var _tween: Tween

func _ready() -> void:
	_main_player = AudioStreamPlayer.new()
	_duck_player = AudioStreamPlayer.new()
	_main_player.bus = "Master"
	_duck_player.bus = "Master"
	_main_player.stream = main_stream
	_duck_player.stream = duck_stream
	_main_player.volume_db = base_volume_db
	_duck_player.volume_db = -80.0
	add_child(_main_player)
	add_child(_duck_player)
	if main_stream and duck_stream:
		play_synced()

func play_synced() -> void:
	_main_player.play(0.0)
	_duck_player.play(0.0)

func set_dialogue_ducking(enable: bool) -> void:
	if _is_ducked == enable:
		return
	_is_ducked = enable
	# Keep exact sample phase lock before crossfading
	if _main_player.playing and _duck_player.playing:
		var pos := _main_player.get_playback_position()
		if absf(_duck_player.get_playback_position() - pos) > 0.015:
			_duck_player.seek(pos)
	if _tween:
		_tween.kill()
	_tween = create_tween().set_parallel(true)
	if enable:
		_tween.tween_property(_main_player, "volume_db", -80.0, crossfade_seconds)
		_tween.tween_property(_duck_player, "volume_db", base_volume_db, crossfade_seconds)
	else:
		_tween.tween_property(_main_player, "volume_db", base_volume_db, crossfade_seconds)
		_tween.tween_property(_duck_player, "volume_db", -80.0, crossfade_seconds)
