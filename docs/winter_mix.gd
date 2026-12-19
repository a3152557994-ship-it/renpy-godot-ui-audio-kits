extends Node
## Attach to a Node named Music. Assign two aligned OGG files in the Inspector.
## Call $Music.set_dialogue(true) when a line opens, false when it closes.
## Both files play together. This controls their relative levels, never the voice.
## Tested in Godot 4.7.2. MIT license below applies to this script only.

@export var standard: AudioStream
@export var dialogue: AudioStream
@export var autoplay := true
@export_range(0.0, 3.0, 0.01, "suffix:s") var fade_seconds := 0.22
@export_range(-60.0, 0.0, 0.5, "suffix:dB") var volume_db := -3.0
@export var bus: StringName = &"Master"

var _player: AudioStreamPlayer
var _pair: AudioStreamSynchronized
var _fade: Tween
var _speaking := false
var _blend := 0.0


func _ready() -> void:
    _player = AudioStreamPlayer.new()
    add_child(_player)
    if autoplay:
        play()


## Call after the node enters the tree. Explicit play starts a new timeline.
func play(from_seconds: float = 0.0) -> bool:
    if _player == null or not _player.is_inside_tree() or not _pair_ok():
        return false
    if not is_finite(from_seconds) or from_seconds < 0.0 or from_seconds >= standard.get_length():
        push_warning("Music start time must be within the track.")
        return false
    if AudioServer.get_bus_index(bus) < 0:
        push_warning("Choose an existing audio bus for Music.")
        return false
    stop()
    _pair = AudioStreamSynchronized.new()
    _pair.stream_count = 2
    _pair.set_sync_stream(0, standard)
    _pair.set_sync_stream(1, dialogue)
    _set_blend(1.0 if _speaking else 0.0)
    _player.bus = bus
    _player.volume_db = volume_db
    _player.stream = _pair
    _player.play(from_seconds)
    return _player.playing


## Reversing direction starts from the current blend. Duplicate calls do nothing.
func set_dialogue(enabled: bool) -> void:
    if enabled == _speaking:
        return
    _speaking = enabled
    _cancel_fade()
    if not is_playing():
        return
    var target := 1.0 if enabled else 0.0
    var seconds := fade_seconds * absf(target - _blend)
    if seconds <= 0.0:
        _set_blend(target)
        return
    _fade = create_tween().set_ignore_time_scale(true)
    _fade.tween_method(_set_blend, _blend, target, seconds)


func stop() -> void:
    _cancel_fade()
    if _player != null:
        _player.stop()


func is_playing() -> bool:
    return _player != null and _player.playing


func get_playback_position() -> float:
    return _player.get_playback_position() if is_playing() else 0.0


func _cancel_fade() -> void:
    if _fade != null and _fade.is_valid():
        _fade.kill()
    _fade = null


func _set_blend(amount: float) -> void:
    # These are alternate mixes of the same performance. Keep linear gains
    # complementary to avoid boosting their shared content at the midpoint.
    _blend = clampf(amount, 0.0, 1.0)
    var main_db := linear_to_db(maxf(1.0 - _blend, 0.000001))
    var line_db := linear_to_db(maxf(_blend, 0.000001))
    # Commit both gains together. Never yield, do I/O or decode under this lock.
    AudioServer.lock()
    _pair.set_sync_stream_volume(0, main_db)
    _pair.set_sync_stream_volume(1, line_db)
    AudioServer.unlock()


func _pair_ok() -> bool:
    if standard == null or dialogue == null or standard == dialogue:
        push_warning("Assign two different files from the same performance.")
        return false
    var length := standard.get_length()
    if length <= 0.0 or absf(length - dialogue.get_length()) > 0.001:
        push_warning("Use matching mixes with the same duration (within 1 ms).")
        return false
    if standard is AudioStreamOggVorbis and dialogue is AudioStreamOggVorbis:
        var a := standard as AudioStreamOggVorbis
        var b := dialogue as AudioStreamOggVorbis
        if a.loop == b.loop and (not a.loop or is_equal_approx(a.loop_offset, b.loop_offset)):
            return true
    if standard is AudioStreamWAV and dialogue is AudioStreamWAV:
        var a := standard as AudioStreamWAV
        var b := dialogue as AudioStreamWAV
        if a.loop_mode == AudioStreamWAV.LOOP_DISABLED and b.loop_mode == AudioStreamWAV.LOOP_DISABLED:
            return true
    push_warning("Use two OGG Vorbis files with matching loop settings or two non-looping WAVs.")
    return false


# SPDX-License-Identifier: MIT
# MIT License
#
# Copyright (c) 2026 Honghong Games Studio
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.
