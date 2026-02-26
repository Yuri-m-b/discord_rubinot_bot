"""Parser functions for Bono bot"""

import json
import jsonschema
import re

import pathlib
from schema import hunting_session_json_schema

HUNTING_SESSION_REGEX = r"""
Session:\s*(?P<session>[\d:]+h)\s*
Raw\s*XP\s*Gain:\s*(?P<raw_xp_gain>[\d.]+)\s*
XP\s*Gain:\s*(?P<xp_gain>[\d.]+)\s*
XP/h:\s*(?P<xp_per_h>[\d.]+)\s*
Raw\s*XP/h:\s*(?P<raw_xp_per_h>[\d.]+)\s*
Loot:\s*(?P<loot>[\d.]+)\s*
Supplies:\s*(?P<supplies>[\d.]+)\s*
Balance:\s*(?P<balance>-?[\d.]+)\s*
Damage:\s*(?P<damage>[\d.]+)\s*
Damage/h:\s*(?P<damage_per_h>[\d.]+)\s*
Healing:\s*(?P<healing>[\d.]+)\s*
Healing/h:\s*(?P<healing_per_h>[\d.]+)\s*
Killed\s*Monsters:\s*
(?P<killed_monsters>(?:\s*\d+x\s+[^\n]+\n?)*)\s*
Looted\s*Items:\s*
(?P<looted_items>(?:\s*\d+x\s+[^\n]+)*)"""


def parse_hunting_session_json(clipboard_data: pathlib.Path) -> dict:
    """Parse the clipboard data from a hunting session JSON file and return structured information."""

    file = json.loads(clipboard_data.read_text(encoding="utf-8"))
    try:
        jsonschema.validate(instance=file, schema=hunting_session_json_schema)
    except jsonschema.ValidationError as exception:
        raise ValueError(f"Invalid JSON data: {exception}")

    return file


def parse_hunting_session(clipboard_data: str) -> dict:
    """Parse the clipboard data from a hunting session and return structured information."""
    parsed_data = {}

    matches = re.search(
        HUNTING_SESSION_REGEX, clipboard_data, re.VERBOSE | re.MULTILINE
    )

    if matches:
        parsed_data = matches.groupdict()

        if parsed_data.get("killed_monsters"):
            killed_monsters = {}
            for line in parsed_data["killed_monsters"].strip().split("\n"):
                line = line.strip()
                if line:
                    match = re.match(r"(\d+)x\s+(.+)", line)
                    if match:
                        count = int(match.group(1))
                        name = match.group(2)
                        killed_monsters[name] = count
            parsed_data["killed_monsters"] = killed_monsters

        if parsed_data.get("looted_items"):
            looted_items = {}
            for line in parsed_data["looted_items"].strip().split("\n"):
                line = line.strip()
                if line:
                    match = re.match(r"(\d+)x\s+(.+)", line)
                    if match:
                        count = int(match.group(1))
                        name = match.group(2)
                        looted_items[name] = count
            parsed_data["looted_items"] = looted_items

    return parsed_data
