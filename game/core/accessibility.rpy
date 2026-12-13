# Player preferences for the OG dialogue and poem screens.

default persistent.high_contrast = False
default persistent.reduce_transparency = False
default persistent.use_alt_poem_font = False

init python:
    # Textbox and namebox are about 2/3 alpha. Use the alpha
    # for opaque backing while retaining softened edges and cutouts.
    _dialogue_backing_mask = Matrix([
        0, 0, 0, 0,
        0, 0, 0, 0,
        0, 0, 0, 0,
        0, 0, 0, 1.5,
    ])

    def accessible_dialogue_panel(art, backing_color):
        mask = Transform(art, matrixcolor=_dialogue_backing_mask)

        if persistent.high_contrast:
            color = "#211b21" if persistent.reduce_transparency else "#211b21ee"
            return AlphaMask(Solid(color), mask)

        panel = Fixed()
        panel.add(AlphaMask(Solid(backing_color), mask))
        panel.add(art)
        return panel

screen accessibility_preferences():
    vbox:
        style_prefix "check"
        spacing gui.pref_spacing

        textbutton _("High Contrast Textboxes"):
            action ToggleField(persistent, "high_contrast")
        textbutton _("Reduce Textbox Transparency"):
            action ToggleField(persistent, "reduce_transparency")
        textbutton _("Readable Poem Font"):
            action ToggleField(persistent, "use_alt_poem_font")
        textbutton _("Self-Voicing"):
            action Preference("self voicing", "toggle")

        if renpy.has_screen("_accessibility"):
            textbutton _("Text and Speech Options"):
                action Show("_accessibility")
