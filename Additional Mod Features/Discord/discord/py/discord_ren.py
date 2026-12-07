# This file contains the Python code for the Discord Rich Presence integration.
# This requires the `pypresence` library to be included in your mod's 'python-packages' folder.
# `pypresence` comes pre-installed with the mod template, but if you deleted it, run
# `pip install pypresence` in your mod's 'python-packages' folder to re-install it.

# Before starting, make a new application on Discord's Developer Portal:
# https://discord.com/developers/applications
# Follow the comments inside of `set_defaults` in order to set up RPC to your liking.

## This import is not used when the game is running, but exists so IDEs reports
## one warning than multiple.
import renpy  # type: ignore
from renpy import NoRollback  # type: ignore
from game.definitions.py.core_ren import persistent

discord_client_id = "YOUR_DISCORD_CLIENT_ID"  # Do not modify this. Modify this in `discord.rpy` instead.

"""renpy
init 10 python:
"""

import asyncio
import struct
import time

from pypresence import AioPresence, PyPresenceException


class DiscordPresence(AioPresence):
    """Keeps the IPC event loop separate from Ren'Py and other add-ons."""

    def update_event_loop(self, loop):
        self.loop = loop


class DiscordRPC(NoRollback):
    connection_errors = (
        PyPresenceException,
        OSError,
        asyncio.TimeoutError,
        asyncio.IncompleteReadError,
        ValueError,
        RuntimeError,
        struct.error,
    )

    def __init__(self, client_id):
        self.client_id = client_id
        self.rpc: DiscordPresence | None = None
        self.loop = None
        self.rpc_connected = False
        self.start = int(time.time())
        self.last_sent = None
        self.attempted_startup = False
        self.set_defaults()

    def set_defaults(self):
        """Customize the activity shown before your script sets a status."""
        self.original_state = {
            "details": renpy.config.name,
            "state": "",
            "large_image": "ddlcmodtemplatelogo",
            "large_text": renpy.config.name,
            "small_image": "",
            "small_text": "",
        }

    def _run(self, operation):
        return self.loop.run_until_complete(asyncio.wait_for(operation, timeout=3.0))

    def _handle_error(self, stage, error):
        renpy.exports.write_log(f"Discord Rich Presence {stage} failed: {error!r}")
        self.disconnect()

    def initialize_rpc(self):
        if renpy.mobile or not persistent.enable_discord or self.rpc is not None:
            return

        self.loop = asyncio.new_event_loop()
        try:
            self.rpc = DiscordPresence(self.client_id, loop=self.loop)
        except self.connection_errors as error:
            self._handle_error("socket lookup", error)

    def connect(self, reset=False):
        if renpy.mobile or not persistent.enable_discord:
            return
        self.attempted_startup = True

        if reset:
            self.reset()
            self.start = int(time.time())
        if self.rpc_connected:
            self._publish()
            return

        self.initialize_rpc()
        if self.rpc is None:
            return

        try:
            self._run(self.rpc.handshake())
        except self.connection_errors as error:
            self._handle_error("handshake", error)
            return

        self.rpc_connected = True
        self._publish()

    def disconnect(self):
        rpc, loop = self.rpc, self.loop
        self.rpc = self.loop = self.last_sent = None
        self.rpc_connected = False
        if loop is None:
            return
        try:
            if rpc is not None and rpc.sock_writer is not None:
                rpc.sock_writer.close()
                loop.run_until_complete(
                    asyncio.wait_for(rpc.sock_writer.wait_closed(), timeout=1.0)
                )
        except self.connection_errors as error:
            renpy.exports.write_log(f"Discord Rich Presence disconnect failed: {error!r}")
        finally:
            loop.close()

    def set_enabled(self, enabled):
        persistent.enable_discord = enabled
        self.attempted_startup = True
        if enabled:
            self.connect()
        else:
            self.disconnect()

    def update(self, **kwargs):
        """Updates only the activity fields supplied by the caller."""
        global last_reported_status_data
        last_reported_status_data = dict(last_reported_status_data)
        last_reported_status_data.update(
            (key, value) for key, value in kwargs.items() if key in self.original_state
        )

    def set(self, **kwargs):
        # Older mods use RPC.set() for the same partial-update behavior.
        self.update(**kwargs)

    def reset(self):
        global last_reported_status_data
        last_reported_status_data = {}

    def _publish(self):
        if not persistent.enable_discord or not self.rpc_connected:
            return
        activity = {
            key: last_reported_status_data.get(key, value)
            for key, value in self.original_state.items()
        }
        activity["start"] = self.start
        if activity == self.last_sent:
            return
        try:
            self._run(self.rpc.update(**{key: value for key, value in activity.items() if value != ""}))
        except self.connection_errors as error:
            self._handle_error("activity update", error)
        else:
            self.last_sent = activity

    def rollback_check(self):
        if (
            not self.attempted_startup
            and persistent.enable_discord
            and not renpy.mobile
        ):
            self.connect()
        else:
            self._publish()

    def on_load(self):
        self._publish()


RPC = DiscordRPC(discord_client_id)

renpy.config.quit_callbacks.append(RPC.disconnect)
renpy.config.after_load_callbacks.append(RPC.on_load)
renpy.config.interact_callbacks.append(RPC.rollback_check)
renpy.config.start_callbacks.append(RPC.reset)
