# Added Optional Features of the DDLC Mod Template
This section contains optional code that you can use in your mod.

## Installation
For most code here, all you need to do is copy the files within the feature folders to your projects' game folder. Everything should work out of the box once you run DDLC again.
> [!NOTE]
> If a file contains its own README, please refer to it.

## Contents

### Better BSODs (Blue Screen of Death)
> This folder contains the code to call a more realistic fake Blue Screen of Death/Kernel Panic to the players' computer, compatible with Windows 7 to 11, OS X -> macOS Tahoe and Linux/Android.

### Better Screen Tear
> This folder contains the code for a improved tear effect for glitches (made by Elckarow).

### Discord
> This folder contains the code to use Discord's Rich Presence in DDLC.

Copy the `discord` folder into the `game` folder of your mod and set `discord_client_id` in `discord.rpy` to your Discord application's client ID. Edit `set_defaults()` in `discord_ren.py` to customize your default presence. In a story label, use `$ RPC.update(details="Chapter 1")` to change individual fields. Existing `RPC.set(...)` calls still work.

The latest story status is retained while Discord is offline and published on reconnect.

### Extras Screen
The extras screen is in `game/core/extras.rpy`. Extra features with a screen appear automatically when they are installed with provided syntax at init time. To add your own extras screen, register its screen name and label during init:

```renpy
init python:
    register_extra("scene_replays", _("Scene Replay"))
```

The destination must be a named Ren'Py screen. You can pass an image path as the optional third argument as it's icon. 

If no extra screens were added, the template will only show the Credits button with Extras omitted. When Extras is available, it includes Credits alongside any other extra screens. Set `enable_extras_menu` to `False` to keep standalone Credits. 
> If you are upgrading with the old copied `extras_screen.rpy`, remove it and migrate your code to the new format so the new screen takes effect.

### Gallery
> This folder contains the code for the gallery menu that shows backgrounds and sprites from your mod.
