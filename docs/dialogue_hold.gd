extends RefCounted
## One instance per dialogue channel. Use one ticket per line or choice panel.
## This script sends state changes only. It never loads or plays audio.
## MIT, Honghong Studio, 2026.

signal speaking_changed(active: bool)

var _next_ticket := 0
var _open := {}


func begin() -> int:
    _next_ticket += 1
    var ticket := _next_ticket
    _open[ticket] = true
    if _open.size() == 1:
        speaking_changed.emit(true)
    return ticket


func finish(ticket: int) -> void:
    if _open.erase(ticket) and _open.is_empty():
        speaking_changed.emit(false)


## Use on scene exit or skip-all. Late callbacks cannot close a new line.
func reset() -> void:
    if not _open.is_empty():
        _open.clear()
        speaking_changed.emit(false)
