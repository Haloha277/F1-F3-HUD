# F1-F3 HUD

A pixel-style Bedrock Resource Pack HUD toolbar based on the supplied reference.

## Target clients
- Minecraft Bedrock Patched 1.26.30
- Minecraft Bedrock 1.26.71

These are compatibility targets, not certified test results. Validate each client separately.

## Layout
Six square bevelled pixel-art buttons in a translucent black toolbar at the top centre: F1, eye, F3, chat, menu and F5. The visual treatment uses custom pixel-art textures.

The eye button is intended to cycle first person → third-person back → third-person front → first person. Its UI button is mapped to the game's native perspective-toggle action; actual action ID and three-state behavior must be verified in each target build. Resource Pack UI JSON cannot implement a custom stateful camera controller by itself.

## Technical changes
- The toolbar definitions are embedded in the already-loaded vanilla `hud_screen.json`; no replacement `_ui_defs.json` is shipped.
- `hud.hud_content` is patched through a `modifications` insertion. It no longer replaces the vanilla HUD tree, preserving hearts, hunger, hotbar, touch controls and other vanilla HUD elements.
- Original pixel-art button textures are stored in `pack/textures/ui/f1f3/`.
- `scripts/build_pack.py` validates JSON and creates `dist/F1-F3-HUD.mcpack`.

## Build
Run `python scripts/build_pack.py`.

## Install
Import the `.mcpack`, activate it in Resource Packs, and keep it above other packs that modify the HUD UI.

## Compatibility
No in-game test has been performed yet on Patched 1.26.30 or 1.26.71. UI definitions and action IDs may differ between patched builds. A successful import is not proof that the buttons work.

## License
Original project textures and source are MIT. Minecraft trademarks and vanilla assets remain property of their owners.
