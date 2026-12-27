# F1-F3 HUD

Pixel-style Bedrock HUD toolbar based on the supplied Bilz reference.

## Toolbar
Six compact icon buttons in a translucent top-centre strip: F1, eye, F3, chat, menu and F5. Button hit areas are 24x28 UI units; icon art is 20x20.

## Input implementation
Buttons now use the vanilla `common_buttons.light_content_button` template and `$pressed_button_name`, rather than custom raw `type: button` mappings. This follows the documented Bedrock JSON UI button pattern.

## Actions and compatibility
- F1 uses `button.hide_gui_all`, which is present in the vanilla HUD screen mappings.
- Menu uses `button.menu_exit`.
- Camera, debug and chat action IDs are retained as intended action hooks but are not verified in Mojang's public sample UI definitions. They must be tested in the target patched clients; the UI pack cannot claim these work until tested.
- Camera cycling through first person, third-person back and third-person front requires a valid native camera-perspective action in the target client.

## Target clients
Minecraft Bedrock Patched 1.26.30 and Minecraft Bedrock 1.26.71 are target versions only; no in-game test has been performed.

## Build
Run `python scripts/build_pack.py`.

## Install
Import the `.mcpack` and activate it in Resource Packs. Put it above other packs that also modify `hud_screen.json`.
