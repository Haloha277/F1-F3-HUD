# F1-F3 HUD

A Bedrock Resource Pack project recreating the compact toolbar from the supplied reference.

## Target clients
- Minecraft Bedrock Patched 1.26.30
- Minecraft Bedrock 1.26.71

These are requested compatibility targets, not claims of verified runtime support. Each must be tested independently because the Bedrock JSON UI is version-sensitive.

## Current scope
- Resource Pack only: no Behavior Pack, Script API, or world commands.
- Compact top-centre toolbar prototype with F1, eye, F3, chat, menu and F5 controls.
- Eye control is intended to cycle the native camera perspectives: first person → third-person back → third-person front → first person.
- Uses vanilla UI assets; no original creator's pack assets are redistributed.

## Build
Run `python scripts/build_pack.py`. Output: `dist/F1-F3-HUD.mcpack`.

## Install
Open the `.mcpack` with Minecraft, activate it under Global Resources or the world's Resource Packs, and place it below other packs that override `hud_screen.json`.

## Compatibility and limitations
The UI definitions are a prototype, not yet certified against either target client. Importing successfully does not prove that all controls work. The native camera perspective cycle is a game-level action; its UI button identifier must be validated in-game. The eye button must not be implemented by running `/camera` commands.

A Resource Pack cannot guarantee control over all UI elements if another active UI pack replaces the same vanilla screen. This project avoids shipping a copied full vanilla HUD file, which would be fragile across versions.

## Layout
```
pack/manifest.json
pack/ui/_ui_defs.json
pack/ui/hud_screen.json
pack/ui/f1_f3_toolbar.json
scripts/build_pack.py
scripts/validate_pack.py
.github/workflows/build.yml
```

## License
Project source: MIT. Minecraft names and vanilla game assets remain property of their respective owners.
