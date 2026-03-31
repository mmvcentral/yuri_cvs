# Yuri Sakazaki (CVS) — MUGEN character

## Introduction

This folder ships **Yuri Sakazaki** styled after **Capcom vs. SNK**–era presentation. In SNK canon she is Ryo Sakazaki’s younger sister, trains in Kyokugen Karate, and appears throughout the *Art of Fighting* and *The King of Fighters* storylines as a spirited, fast-moving karateka.

- **MUGEN display name:** Yuri Sakazaki (CVS)  
- **Original MUGEN author:** Warusaki3 (see `yuri_cvs.def` and `docs/log.md`)  
- **Packaged date (def):** 2010-08-18  
- **Sprites / animation tooling:** Fighter Factory Ultimate (per headers in `yuri_cvs.def` and `cvsyuri.air`)

Underlying character rights belong to **SNK**; this release is a fan MUGEN implementation.

## Documentation index

| Document | Contents |
|----------|----------|
| [docs/log.md](docs/log.md) | Version metadata, file roles, and space for future change history |
| [docs/TRANSLATION.md](docs/TRANSLATION.md) | Japanese → English reference for comments and UI strings (no translation tables in this readme) |
| [technique.txt](technique.txt) | Command notation reference |

## Fight system architecture (high level)

### File roles

| File | Purpose |
|------|---------|
| `yuri_cvs.def` | Character definition: sprites, sounds, palettes, `st` chain |
| `cvsyuri.cns` | Main state machine: `[Data]`, normals, specials, supers, throws, groove variables |
| `cvs_common.cns` | Shared engine states (walk, jump, guard, Just Defend, throws, win poses) |
| `groove.cns` | CVS2-style **Groove** selection helper, super gauge / Groove Point UI, bonus messages |
| `cvsyuri.cmd` | Command definitions + `Statedef -1` routing into states |
| `config.txt` | Small HUD helper tweaks (Groove Point icon offsets) |

`stcommon = common1.cns` is expected from your MUGEN `data/` (not bundled here).

### Groove mode (`var(20)`)

The implementation follows **Capcom vs. SNK 2**–style grooves (power bars, OC / MAX modes, etc.). At round start, `groove.cns` runs a helper state so the player can pick a groove; `var(20)` stores the selection and drives differences in:

- **Power costs** for supers, guard cancels, rolls, and MAX / OC activations  
- **Run vs step:** forward `FF` maps to run or step depending on groove  
- **Damage / gauge rules:** other `var` / `fvar` slots track scaling, MAX timers, and Groove Points

Details of each groove’s costs appear as triggers on supers and system moves inside `cvsyuri.cmd` and `cvsyuri.cns` (search for `var(20)`).

### Animation vs gameplay

- **`cvsyuri.air`:** animation list (timings, CLSN, elements).  
- **States** reference `anim` numbers and `animelemtime` for cancel windows; supers use large state ranges (e.g. 3000–3299) with power and projectile guards (`NumProjID`, `NumHelper`) in `cvsyuri.cmd`.

### Notable system hooks

- **Just Defend / guard:** `cvs_common.cns` implements guard shake, JD bonuses, and guard-cancel paths referenced from `cvsyuri.cmd`.  
- **Throw escape:** `fvar(2)` and shared throw states in `cvs_common.cns`.  
- **Counter hits / bonus icons:** `groove.cns` draws gauge-side messaging; Yuri-specific attack comments sit in `cvsyuri.cns`.

### Counterplay (design intent)

- **Projectile limits:** Ko-oh Ken / Haoh Sho Ken / Rai-oh Ken use `NumProjID` / `NumHelper` checks so only one relevant projectile is active—opponents can answer with hops, invuln, or guard-cancel movement where grooves allow.  
- **Supers:** three punch strengths map to light / medium / heavy versions; timing and `power` thresholds differ by groove.  
- **Guard cancels:** `gc` / `recovery` commands in `cvsyuri.cmd` route to guard-cancel attack or dodge states when `var(20)` and `power` conditions match.

## License

This readme does **not** replace the author’s original distribution terms. The MUGEN work is provided under community norms; **respect the original creator’s readme and license** bundled with the character if present.

### Creative Commons reference

Where the original author distributed materials under a **Creative Commons** license, you should **follow that exact license text** from the author’s package. If no CC text is included, prefer:

- **CC BY-NC-SA** (Attribution, NonCommercial, ShareAlike) as a common match for non-commercial MUGEN releases—**only** if it matches what the author stated.

**Attribution:** Warusaki3 (original MUGEN implementation). **IP:** SNK for Yuri Sakazaki and related assets.
