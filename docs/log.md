# Creator and change log

This file collects version metadata and notes tied to the original distribution, so the main `readme.md` can stay free of long journal-style content.

## Packaged metadata (from `yuri_cvs.def`)

- **Internal name:** `cvsyuri`
- **Display name:** Yuri Sakazaki (CVS)
- **Author:** Warusaki3
- **Version date:** 2010-08-18
- **Target engine:** MUGEN 2003-06-14 (per `[Info]` block)
- **Tooling note:** Header in `yuri_cvs.def` and animation file indicate **Fighter Factory Ultimate** (Virtualltek) as the authoring environment.

## Storyboard placeholders

The `[Arcade]` section in `yuri_cvs.def` leaves `intro.storyboard` and `ending.storyboard` commented out; no bundled storyboard filenames are active in this definition.

## Related files in this folder

| File | Role |
|------|------|
| `cvsyuri.cns` | Main character states, move logic, groove variables |
| `cvs_common.cns` | Shared system states (movement, guard, throws, etc.) |
| `groove.cns` | Groove selection UI, gauge helpers, bonus messages |
| `cvsyuri.cmd` | Command definitions and `Statedef -1` move routing |
| `config.txt` | Groove HUD helper tweak parameters |
| `technique.txt` | Move list reference (notation) |

No separate author changelog file was present in the original tree beyond the `.def` metadata above; future edits can be appended under dated sections here.
