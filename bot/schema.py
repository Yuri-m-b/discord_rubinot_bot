"""Schema definitions for Bono bot data structures"""

__JSON_SCHEMA__ = "Schema"
__JSON_SCHEMA_VERSION__ = "0.1.0"

hunting_session_json_schema = {
    __JSON_SCHEMA__: __JSON_SCHEMA_VERSION__,
    "title": "Hunting Session Data",
    "type": "object",
    "properties": {
        "SessionStart": {"type": "string"},
        "SessionEnd": {"type": "string"},
        "SessionLength": {"type": "string"},
        "RawXPGain": {"type": "string"},
        "XPGain": {"type": "string"},
        "XPGainHour": {"type": "string"},
        "RawXPGainHour": {"type": "string"},
        "Loot": {"type": "string"},
        "Supplies": {"type": "string"},
        "Balance": {"type": "string"},
        "Damage": {"type": "string"},
        "DamageHour": {"type": "string"},
        "Healing": {"type": "string"},
        "HealingHour": {"type": "string"},
        "KilledMonsters": {"type": "array", "items": {"type": "string"}, "minItems": 0},
        "LootedItems": {"type": "array", "items": {"type": "string"}, "minItems": 0},
    },
}
