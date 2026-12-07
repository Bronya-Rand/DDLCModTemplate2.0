# This file contains the Python code for the Content Warning system from the mobile version of DDLC.

# The logic for displaying the content warning is handled here,
# while the display code is in `content_warnings.rpy` in the `wip` directory.

## These import is not used when the game is running, but exists so IDEs reports
## one warning than multiple.
from game.definitions.py.core_ren import pause, persistent, store
import renpy  # type: ignore

persistent.content_warnings_enabled = False

"""renpy
init python:
"""


def log_content_warning(warning_text: str):
    """
    Logs the content warning to the history.

    :param warning_text: The content warning text to log.
    :type warning_text: str
    """
    store.mc.add_history(None, "", (_("Content Warning: ") + warning_text))


def show_content_warning(warning_text: str, can_skip: bool = False):
    """
    Shows a content warning popup with the given warning text.

    :param warning_text: The content warning text to display.
    :type warning_text: str
    """
    if not persistent.content_warnings_enabled:
        return

    renpy.audio.music.set_volume(0.5, channel="music")
    try:
        return renpy.call_screen(
            "content_warning_popup", warning_text=warning_text, can_skip=can_skip
        )
    finally:
        renpy.audio.music.set_volume(1.0, channel="music", delay=2.0)


def show_poem_content_warning(special_poem: int):
    """
    Shows a content warning for specific special poems.
    Displays a content warning for certain special poems based on their number
    or None if no warning is needed.

    :param special_poem: The special poem number.
    :type special_poem: int
    """
    poem_warnings = {
        1: "Crude sketch of a stick figure in the likeness of a character hanging from a noose.",
        4: "First-person written account glorifying self-harm via cutting, and considering potential suicide. Visual depiction of blood smeared on paper.",
        9: "First-person written references to implied neglect and potential parental abuse, including withholding food.",
        10: "Brief, first person written account of implied mental health struggles and potential future self harm.",
        11: "First-person written account of implied drowning and accompanying panic, physical struggle, and claustrophobia.",
    }

    if special_poem in poem_warnings:
        show_content_warning(poem_warnings[special_poem])
