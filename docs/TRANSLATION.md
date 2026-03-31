# Japanese → English comment translation table

Original Japanese comments appeared in **Shift-JIS (CP932)** in several files, with **UTF-8** sections mixed into `cvsyuri.cns`. English equivalents below are what was applied to in-file comments. Use this as the canonical reference if you merge updates from a Japanese-only fork.

## Command file section headers (`cvsyuri.cmd`)

| Original | English |
|----------|---------|
| 超必殺技 | Super moves |
| 必殺技 | Special moves |
| ２回押し技 | Double-tap moves |
| ２・３個の同時押し技 | Two/three-button combinations |
| 方向とボタンで出す技 | Direction + button moves |
| ボタン設定（いじらない） | Button mapping (do not edit) |
| 押しっぱなし設定（いじらない） | Hold bindings (do not edit) |
| （前ブロッキングコマンド） | (forward-guard command) |
| （下ブロッキングコマンド） | (down-guard command) |
| （グルーヴセレクト用） | (groove select) |
| 下の記述↓は絶対に消さないでください。 | Do not delete anything below this line. |

## Config helper (`config.txt`)

| Original | English |
|----------|---------|
| グルーヴポイントの表示設定（var(0)の数値を弄ってください） | Groove Points display settings (edit var(0) bitmask as needed) |
| グルーヴポイントの表示あり / なし | show / hide Groove Points |
| グルーヴゲージのDoubleRes設定 | Groove gauge DoubleRes settings |
| メッセージアイコンの表示Y座標補正 | Message icon display Y offset |
| グルーヴポイントの表示X座標補正 | Groove Points display X offset |
| グルーヴポイントの表示Y座標補正 | Groove Points display Y offset |

## Core variable legend (`cvsyuri.cns` header)

See the in-file English lines under `;Var(` and `;fvar(` at the top of `cvsyuri.cns`. Original Japanese described:

- **ジャストディフェンス** → Just Defend  
- **グルーヴ** → Groove (C / S / N / K / etc. modes)  
- **オリコン** → Original Combo (OC)  
- **パワー** → Power / gauge  

## Move and state labels (examples)

| Original | English |
|----------|---------|
| 虎煌拳 | Ko-oh Ken |
| 空牙 | Kuuga |
| 裏空牙 | Ura Kuuga |
| 雷煌拳 | Rai-oh Ken |
| 砕破 | Sai-ha |
| 百裂ビンタ | Hyakuretsu Binta |
| 覇王翔吼拳 | Haoh Sho Koh Ken |
| 飛燕烈孔 | Hi-en Rekko |
| 飛燕鳳凰脚 | Hi-en Hoh-kyaku |
| 燕翼 | Tsubasa (hop kick chain) |
| いづな落とし | Izuna Otoshi |
| 美・サイレント投げ | Bi Silent Nage |
| 鬼はりて | Oniharite |

## Groove HUD fragments (`groove.cns` inline tags)

| Original | English |
|----------|---------|
| 背景 / ゲージ / ゲージMAX | background / gauge / gauge MAX |
| 枠1P / 枠2P | frame P1 / frame P2 |
| ランプ / 点灯 | lamp / lamp on |
| 怒（大） | rage (large) |
| 炎 | flames |

## Common system (`cvs_common.cns`)

| Original | English |
|----------|---------|
| ガード音 | guard sound |
| エフェクト | effect |
| 立ちジャストディフェンス | Standing Just Defend |
| しゃがみジャストディフェンス | Crouch Just Defend |
| 三角跳び | Triangle jump |
| ブロッキング（立ち/屈/空中） | Standing / crouch / air block |

## Predator KO / vs Kuromaru (`cvsyuri.cns` optional states)

| Original | English |
|----------|---------|
| ●捕食KO関連 | Predator KO related |
| ●捕食KO時に喘ぐ_最初の悲鳴 | Predator KO vocal (first cry) |
| ●捕食KO時に喘ぐ | Predator KO vocal (loop) |
| クチャクチャ音1 | Chew sound 1 |

## Author string note

Some triggers reference another author tag written with a Unicode closing quote after `H` (see `cvs_common.cns` throw escape list). That is a **literal MUGEN `AuthorName` string**, not a translation key.
