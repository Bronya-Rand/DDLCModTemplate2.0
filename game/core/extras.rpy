# Optional features register their menu destinations during init.

init -20 python:
    _extras_entries = {}

    def register_extra(screen_name, label, icon=None):
        """Adds a translated label and optional icon for a named menu screen."""
        _extras_entries[screen_name] = (label, icon)

    def available_extras():
        return [
            (screen_name, label, icon)
            for screen_name, (label, icon) in _extras_entries.items()
            if renpy.has_screen(screen_name)
            and (screen_name != "gallery" or getattr(renpy.store, "enable_gallery", True))
            and (screen_name != "achievements" or getattr(renpy.store, "enable_achievements", True))
        ]

    # Recognize existing Gallery and Awards add-ons without requiring edits.
    register_extra("gallery", _("Gallery"), "mod_assets/mod_extra_images/gallery.png")
    ## register_extra("achievements", _("Awards"), "mod_assets/mod_extra_images/achievements.png")

screen extras():
    tag menu

    default max_rows = 3

    use game_menu(_("Extras")):
        python:
            row_count = max(1, math.ceil(len(available_extras()) + 1 / max_rows))

        fixed:
            vpgrid id "ext":
                rows row_count
                cols max_rows

                xalign 0.5
                spacing 18

                for screen_name, label, icon in available_extras():
                    use extras_tile(label, icon, ShowMenu(screen_name))

                use extras_tile(_("Credits"), "mod_assets/mod_extra_images/about.png", ShowMenu("about"))


        # hbox:
        #     xalign 0.5
        #     box_wrap True
        #     spacing 18

        #     for screen_name, label, icon in available_extras():
        #         use extras_tile(label, icon, ShowMenu(screen_name))
        #     use extras_tile(_("Credits"), "mod_assets/mod_extra_images/about.png", ShowMenu("about"))

screen extras_tile(label, icon, action):
    button:
        style "extras_tile_button"
        action action

        vbox:
            xalign 0.5
            yalign 0.5
            spacing 12

            if icon:
                add icon xalign 0.5
            text "[label!t]" style "extras_tile_text"

style extras_tile_button is gui_button:
    xsize 184
    yminimum 128
    padding (10, 12)
    background Solid("#fff0f6")
    hover_background Solid("#ffd9eb")

style extras_tile_text is gui_text:
    xalign 0.5
    text_align 0.5
    color "#211b21"
    outlines []
