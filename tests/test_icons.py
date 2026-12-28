"""Icons shipped in icons.json."""

import json
from pathlib import Path

from custom_components.rehau_neasmart.api.models import RoomMode

ICONS = Path(__file__).parent.parent / "custom_components/rehau_neasmart/icons.json"


def test_every_room_preset_has_an_icon() -> None:
    icons = json.loads(ICONS.read_text(encoding="utf-8"))
    presets = icons["entity"]["climate"]["room"]["state_attributes"]["preset_mode"]

    assert set(presets["state"]) == {mode.value for mode in RoomMode}
