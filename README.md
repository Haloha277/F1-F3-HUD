# F1-F3 HUD

Compact touch-oriented Bedrock HUD toolbar.

## Latest input/layout patch
- Toolbar moved down from the vanilla top-centre HUD icon row to avoid overlapping the built-in HUD buttons.
- Toolbar panel: 210 x 44 UI units.
- Each touch button: 32 x 36 UI units; icon: 22 x 22.
- Explicit `button.menu_select` pressed and `button.menu_ok` focused mappings are declared on the custom button template. The action target is supplied by each button instance.
- Buttons use the vanilla `common_buttons.light_content_button` control template.

## Important limitations
The explicit mappings make the custom controls receive the standard select input, but do not prove that every destination action is implemented by every patched client. In particular, the camera-cycle, debug overlay, and chat action IDs must be verified in-game on the target versions. A Resource Pack cannot add arbitrary gameplay scripting to a vanilla client.

## Target versions
Minecraft Bedrock Patched 1.26.30 and Minecraft Bedrock 1.26.71 are intended targets. No live device test is available in this repository.
