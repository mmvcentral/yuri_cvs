#!/usr/bin/env python3
"""One-off translation helper (already applied to this tree).

WARNING: Do not re-run blindly. This project mixes CP932 and UTF-8; re-processing
can mangle mixed sections. Prefer editing comments directly and updating
docs/TRANSLATION.md if you add Japanese notes again.
"""
from __future__ import annotations

import pathlib
import re
import sys

ENC = "cp932"

# Exact line replacements (full stripped line as key)
EXACT: dict[str, str] = {}

# Longest-first fragment replacements for partial / compound lines
FRAGMENTS: list[tuple[str, str]] = []


def _add_exact(jp: str, en: str) -> None:
    EXACT[jp] = en


def _load_exact_blocks() -> None:
    # Var / fvar legend (cvsyuri.cns header)
    _add_exact(";Var(0)  = ジャストディフェンス硬直時間", ";Var(0)  = Just Defend hitstop duration")
    _add_exact(";Var(1)  = ", ";Var(1)  = ")
    _add_exact(";Var(2)  = ", ";Var(2)  = ")
    _add_exact(";Var(3)  = ジャンプ管理1（距離）", ";Var(3)  = Jump control 1 (distance)")
    _add_exact(";Var(4)  = ジャンプ管理2（高さ）", ";Var(4)  = Jump control 2 (height)")
    _add_exact(";Var(5)  = 強弱管理", ";Var(5)  = Strength level (button strength)")
    _add_exact(";Var(6)  = 　　　　使用済み", ";Var(6)  =        (used)")
    _add_exact(";Var(7)  = Cグルーヴパワー量による攻撃力変動", ";Var(7)  = C-Groove: attack scaling by power gauge level")
    _add_exact(";Var(8)  = 残りライフ量による攻撃力変動", ";Var(8)  = Attack scaling by remaining life")
    _add_exact(";Var(9)  = 相手残りライフ量による攻撃力変動", ";Var(9)  = Attack scaling by opponent remaining life")
    _add_exact(";Var(10) = ブロッキング前入力", ";Var(10) = Forward/guard input buffer")
    _add_exact(";Var(11) = ブロッキング下入力", ";Var(11) = Down/guard input buffer")
    _add_exact(";Var(12) = モード判定用", ";Var(12) = Mode flags")
    _add_exact(";Var(13) = 瞬獄殺KO判定用", ";Var(13) = Shun Goku Satsu KO check")
    _add_exact(";Var(14) = SグルーヴパワーMAX残り時間", ";Var(14) = S-Groove: Power MAX remaining time")
    _add_exact(";Var(15) = NグルーヴパワーMAX残り時間", ";Var(15) = N-Groove: Power MAX remaining time")
    _add_exact(";Var(16) = オリコン残り時間", ";Var(16) = Original Combo (OC) remaining time")
    _add_exact(";Var(17) = オリコン時ヒット数用", ";Var(17) = OC hit count")
    _add_exact(";Var(18) = オリコンOn/Off", ";Var(18) = OC on/off")
    _add_exact(";Var(19) = オリコン時残りゲージ量", ";Var(19) = OC remaining gauge")
    _add_exact(";Var(20) = グルーヴ判定", ";Var(20) = Groove type")
    _add_exact(";Var(21) = KグルーヴパワーMAXによる攻撃力変動", ";Var(21) = K-Groove: attack change when Power MAX")
    _add_exact(";Var(22) = 強制fall=0時juggle判別用", ";Var(22) = Juggle check when forced fall=0")
    _add_exact(";Var(23) = 追い討ち用", ";Var(23) = Pursuit / OTG use")
    _add_exact(";Var(24) = グルーヴによるパワー増加量変動", ";Var(24) = Groove-based power gain scaling")
    _add_exact(";Var(25) = ジャストディフェンス入力", ";Var(25) = Just Defend input")
    _add_exact(";Var(26) = 前ラウンド勝敗判定", ";Var(26) = Previous round win/loss")
    _add_exact(";Var(27) = KOボイス判定", ";Var(27) = KO voice selection")
    _add_exact(";Var(28) = ", ";Var(28) = ")
    _add_exact(";Var(29) = ", ";Var(29) = ")
    _add_exact(";Var(30) = ", ";Var(30) = ")
    _add_exact(";Var(31) = Kグルーヴライフ残量によるパワー増加量変動", ";Var(31) = K-Groove: power gain by remaining life")
    _add_exact(";Var(32) = roundstate3時間経過", ";Var(32) = Elapsed time in roundstate 3")
    _add_exact(";Var(33) = ", ";Var(33) = ")
    _add_exact(";Var(34) = 前ブロッキング入力後ニュートラルに戻したか否か", ";Var(34) = Returned to neutral after forward guard input")
    _add_exact(";Var(35) = 下ブロッキング入力後ニュートラルに戻したか否か", ";Var(35) = Returned to neutral after down guard input")
    _add_exact(";Var(36) = Hit判定", ";Var(36) = Hit detection flags")
    _add_exact(";Var(37) = gethitvar(hitshaketime)", ";Var(37) = gethitvar(hitshaketime)")
    _add_exact(";Var(38) = カウンターヒットエフェクト表示位置（X軸）（攻撃）", ";Var(38) = Counter hit FX position X (attacker)")
    _add_exact(";Var(39) = カウンターヒットエフェクト表示位置（Y軸）（攻撃）", ";Var(39) = Counter hit FX position Y (attacker)")
    _add_exact(";Var(40) = コンボ制限用1", ";Var(40) = Combo limiter 1")
    _add_exact(";Var(41) = カウンターヒット用", ";Var(41) = Counter hit use")
    _add_exact(";Var(42) = コンボ制限用2", ";Var(42) = Combo limiter 2")
    _add_exact(";Var(43) = Kグルーヴ怒りMAX中判定", ";Var(43) = K-Groove: Rage MAX active")
    _add_exact(";Var(44) = 残像再発生用", ";Var(44) = Afterimage respawn")
    _add_exact(";Var(45) = 食らい判定再出現用", ";Var(45) = Hurtbox re-enable")
    _add_exact(";var(46) = GetHitVar(damage)", ";var(46) = GetHitVar(damage)")
    _add_exact(";Var(47) = MAXヒット数", ";Var(47) = MAX hit count")
    _add_exact(";Var(48) = プレイヤー状態", ";Var(48) = Player state flags")
    _add_exact(";Var(49) = 相手状態", ";Var(49) = Opponent state flags")
    _add_exact(";Var(50) = グルーヴポイント", ";Var(50) = Groove Points")
    _add_exact(";var(51) = ラウンド開始からの経過時間", ";var(51) = Time since round start")
    _add_exact(";Var(52) = キャラ判別", ";Var(52) = Character ID")
    _add_exact(";var(53) = 相手ライフ（ダメージ前）", ";var(53) = Opponent life (before damage)")
    _add_exact(";var(54) = コンプリートボーナス用", ";var(54) = Complete bonus")
    _add_exact(";var(55) = コンプリートボーナス用2", ";var(55) = Complete bonus 2")
    _add_exact(";var(56) = matchover時間経過", ";var(56) = Time since match over")
    _add_exact(";var(57) = 相手動作によるゲージ消去判定", ";var(57) = Gauge drain by opponent action")
    _add_exact(";Var(58) = ファーストストライク判定", ";Var(58) = First strike flag")
    _add_exact(";Var(59) = AI判定", ";Var(59) = AI mode flag")
    _add_exact(";fvar(0)  = コンボ補正", ";fvar(0)  = Combo scaling")
    _add_exact(";fvar(1)  = ガード中State判定", ";fvar(1)  = Guard state check")
    _add_exact(";fvar(2)  = 投げ抜け判定", ";fvar(2)  = Throw tech / mash check")
    _add_exact(";fvar(3)  = グルーヴポイント表示On/Off", ";fvar(3)  = Groove Points display on/off")
    _add_exact(";fvar(4)  = ", ";fvar(4)  = ")
    _add_exact(";fvar(5)  = ボーナスメッセージアイコン表示一段目有無", ";fvar(5)  = Bonus message icon row 1 visible")
    _add_exact(";fvar(6)  = ボーナスメッセージアイコン表示二段目有無", ";fvar(6)  = Bonus message icon row 2 visible")
    _add_exact(";fvar(7)  = ボーナスメッセージアイコン表示三段目有無", ";fvar(7)  = Bonus message icon row 3 visible")
    _add_exact(";fvar(8)  = アイコン種類", ";fvar(8)  = Icon type")
    _add_exact(";fvar(9)  = フィニッシュヒット判定", ";fvar(9)  = Finish hit check")
    _add_exact(";fvar(10) = 攻撃力補正", ";fvar(10) = Damage scaling")
    _add_exact(";fvar(11) = roundstate4経過時間", ";fvar(11) = Elapsed time in roundstate 4")
    _add_exact(";fvar(12) = ライフ", ";fvar(12) = Life")
    _add_exact(";fvar(13) = KグルーヴパワーMAX残り時間", ";fvar(13) = K-Groove: Power MAX remaining time")
    _add_exact(";fvar(14) = パーフェクト判定", ";fvar(14) = Perfect round check")
    _add_exact(";fvar(15) = カウンターヒットメッセージ用", ";fvar(15) = Counter hit message")
    _add_exact(";fvar(16) = DoubleRes設定（ゲージのみ）", ";fvar(16) = DoubleRes (gauge resolution only)")
    _add_exact(";fvar(17) = ", ";fvar(17) = ")
    _add_exact(";fvar(18) = ", ";fvar(18) = ")
    _add_exact(";fvar(19) = KOボイス種類判定", ";fvar(19) = KO voice type")
    _add_exact(";fvar(20) = やられ時にゲージ消去をする相手動作の判定", ";fvar(20) = Opponent action that clears gauge on hit")
    _add_exact(";fvar(21) = パワー溜まった時の音用", ";fvar(21) = Power full sound cue")
    _add_exact(";fvar(22) = リバーサル判定用1", ";fvar(22) = Reversal check 1")
    _add_exact(";fvar(23) = リバーサル判定用2", ";fvar(23) = Reversal check 2")
    _add_exact(";fvar(24) = GP表示背景色変化用", ";fvar(24) = GP display background tint")
    _add_exact(";fvar(25) = 燃焼、感電エフェクト用", ";fvar(25) = Burn / shock FX")
    _add_exact(";fvar(26) = 空中コンボ用", ";fvar(26) = Air combo use")
    _add_exact(";fvar(27) = ", ";fvar(27) = ")
    _add_exact(";fvar(28) = ", ";fvar(28) = ")
    _add_exact(";fvar(29) = ", ";fvar(29) = ")
    _add_exact(";fvar(30) = ", ";fvar(30) = ")
    _add_exact(";fvar(31) = ", ";fvar(31) = ")
    _add_exact(";fvar(32) = ", ";fvar(32) = ")
    _add_exact(";fvar(33) = ", ";fvar(33) = ")
    _add_exact(";fvar(34) = ", ";fvar(34) = ")
    _add_exact(";fvar(35) = ", ";fvar(35) = ")
    _add_exact(";fvar(36) = 強制停止中ガード不能時間", ";fvar(36) = Guard-disabled window during hitstop")
    _add_exact(";fvar(37) = メッセージアイコンの表示Y座標補正", ";fvar(37) = Message icon Y offset")
    _add_exact(";fvar(38) = 空中復帰誘導", ";fvar(38) = Air recovery guidance")
    _add_exact(";fvar(39) = ゲームシステム判別", ";fvar(39) = Game system flags")


def _load_fragments() -> None:
    global FRAGMENTS
    pairs = [
        ("config呼び出し", "config include"),
        ("グルーヴセレクト", "Groove select"),
        ("グルーヴポイント（非表示）", "Groove Points (hidden)"),
        ("グルーヴポイント", "Groove Points"),
        ("グルーヴゲージ表示", "Groove gauge display"),
        ("スーパーコンボレベルゲージ", "Super Combo level gauge"),
        ("スーパーコンボゲージ", "Super Combo gauge"),
        ("オリジナルコンボゲージ", "Original Combo gauge"),
        ("エクストラレベルゲージ", "Extra level gauge"),
        ("エクストラゲージ", "Extra gauge"),
        ("アドヴァンストパワーゲージ", "Advanced Power gauge"),
        ("パワーMAXゲージ", "Power MAX gauge"),
        ("ナレーション（ファーストアタック）ナレーション（何もなし）", "Narration (first attack) / (none)"),
        ("ナレーション（ファーストアタック）", "Narration (first attack)"),
        ("ナレーション（大ダメージ）", "Narration (big damage)"),
        ("ナレーション（コンボ）", "Narration (combo)"),
        ("上矢印", "up arrow"),
        ("下矢印", "down arrow"),
        ("自分側", "self side"),
        ("相手側", "opponent side"),
        ("背景1P", "background P1"),
        ("背景2P", "background P2"),
        ("背景", "background"),
        ("ゲージMAX", "gauge MAX"),
        ("ゲージ1", "gauge 1"),
        ("ゲージ2", "gauge 2"),
        ("ゲージ3", "gauge 3"),
        ("ゲージ", "gauge"),
        ("枠1P", "frame P1"),
        ("枠2P", "frame P2"),
        ("点灯1", "lamp on 1"),
        ("点灯2", "lamp on 2"),
        ("点灯3", "lamp on 3"),
        ("ランプ1", "lamp 1"),
        ("ランプ2", "lamp 2"),
        ("ランプ3", "lamp 3"),
        ("怒（大）", "rage (large)"),
        ("炎", "flames"),
        ("GP表示", "GP display"),
        ("オリコン発動エフェクト", "OC activation effect"),
        ("カウンターヒットエフェクト", "Counter hit effect"),
        ("ガードキャンセルエフェクト", "Guard cancel effect"),
        ("ジャンプエフェクト", "Jump effect"),
        ("スパコン発動エフェクト(CAPCOM)", "Super activation effect (CAPCOM)"),
        ("スパコン発動エフェクト(SNK)", "Super activation effect (SNK)"),
        ("パワー溜めエフェクト", "Power charge effect"),
        ("タイムオーバー引き分け", "Time over draw"),
        ("タイムオーバー負け", "Time over loss"),
        ("KO後AI暴れ防止", "Post-KO AI suppression"),
        ("KO時カウンターヒット用", "KO-time counter hit"),
        ("KO時ボイス", "KO voice"),
        ("KO時演出", "KO presentation"),
        ("KO時", "on KO"),
        ("Kグルーヴ怒りゲージシステム", "K-Groove rage gauge system"),
        ("MAXコンボボーナス", "MAX combo bonus"),
        ("NグルーヴMAX発動", "N-Groove MAX activation"),
        ("SグルーヴパワーMAXシステム", "S-Groove Power MAX system"),
        ("roundstate=3（KO～Win）フレーム経過数", "roundstate=3 (KO to win) frame count"),
        ("roundstate=4（Win）フレーム経過数", "roundstate=4 (win pose) frame count"),
        ("バイタリティボーナス", "Vitality bonus"),
        ("パーフェクトボーナス", "Perfect bonus"),
        ("勝利時ボーナス", "Victory bonus"),
        ("リバーサルボーナス", "Reversal bonus"),
        ("コンプリートボーナス用", "Complete bonus"),
        ("ファイネストKO時演出", "Finest KO presentation"),
        ("投げ抜け（byH\"さん）", "Throw escape (by H\")"),
        ("三角跳び", "Triangle jump"),
        ("歩き", "Walk"),
        ("ジャンプ着地", "Jump landing"),
        ("ジャンプ開始", "Jump startup"),
        ("ジャンプ", "Jump"),
        ("ステップ着地", "Step landing"),
        ("ステップ", "Step"),
        ("ラン停止", "Run stop"),
        ("ラン", "Run"),
        ("バックステップ（着地）", "Back step (landing)"),
        ("バックステップ", "Back step"),
        ("回り込み", "Roll / dodge through"),
        ("避け", "Evade"),
        ("挑発", "Taunt"),
        ("振り向き", "Turn around"),
        ("燕翼（着地）", "Tsubasa (landing)"),
        ("燕翼", "Tsubasa / hop kick chain"),
        ("空牙（着地）", "Kuuga (landing)"),
        ("空牙", "Kuuga"),
        ("裏空牙（着地）", "Ura Kuuga (landing)"),
        ("裏空牙", "Ura Kuuga"),
        ("虎煌拳（エフェクト）1", "Ko-oh Ken (effect) 1"),
        ("虎煌拳（飛び道具）（消滅）2", "Ko-oh Ken (proj) (destroy) 2"),
        ("虎煌拳（飛び道具）（消滅）", "Ko-oh Ken (proj) (destroy)"),
        ("虎煌拳（飛び道具）", "Ko-oh Ken (projectile)"),
        ("虎煌拳", "Ko-oh Ken"),
        ("雷煌拳（エフェクト）1", "Rai-oh Ken (effect) 1"),
        ("雷煌拳（着地）", "Rai-oh Ken (landing)"),
        ("雷煌拳（飛び道具）（着弾）1", "Rai-oh Ken (proj) (impact) 1"),
        ("雷煌拳（飛び道具）（消滅）", "Rai-oh Ken (proj) (destroy)"),
        ("雷煌拳（飛び道具）", "Rai-oh Ken (projectile)"),
        ("雷煌拳", "Rai-oh Ken"),
        ("砕破（飛び道具）（消滅）", "Sai-ha (proj) (destroy)"),
        ("砕破（飛び道具）", "Sai-ha (projectile)"),
        ("砕破", "Sai-ha"),
        ("百裂ビンタ（ガード）2", "Hyakuretsu Binta (guard) 2"),
        ("百裂ビンタ（ガード）1", "Hyakuretsu Binta (guard) 1"),
        ("百裂ビンタ（成功）", "Hyakuretsu Binta (success)"),
        ("百裂ビンタ（相手）2", "Hyakuretsu Binta (P2) 2"),
        ("百裂ビンタ（相手）1", "Hyakuretsu Binta (P2) 1"),
        ("百裂ビンタ（着地）", "Hyakuretsu Binta (landing)"),
        ("百裂ビンタ", "Hyakuretsu Binta"),
        ("覇王翔吼拳（飛び道具）（消滅）", "Haoh Sho Koh Ken (proj) (destroy)"),
        ("覇王翔吼拳（飛び道具）", "Haoh Sho Koh Ken (projectile)"),
        ("覇王翔吼拳", "Haoh Sho Koh Ken"),
        ("飛燕烈孔（着地）", "Hi-en Rekko (landing)"),
        ("飛燕烈孔", "Hi-en Rekko"),
        ("飛燕鳳凰脚（ガード）", "Hi-en Hoh-kyaku (guard)"),
        ("飛燕鳳凰脚（成功）", "Hi-en Hoh-kyaku (success)"),
        ("飛燕鳳凰脚（着地）2", "Hi-en Hoh-kyaku (landing) 2"),
        ("飛燕鳳凰脚（着地）", "Hi-en Hoh-kyaku (landing)"),
        ("飛燕鳳凰脚", "Hi-en Hoh-kyaku"),
        ("いづな落とし（掴みモーション）", "Izuna Otoshi (grab motion)"),
        ("いづな落とし（相手）3", "Izuna Otoshi (P2) 3"),
        ("いづな落とし（相手）2", "Izuna Otoshi (P2) 2"),
        ("いづな落とし（相手）", "Izuna Otoshi (P2)"),
        ("いづな落とし3", "Izuna Otoshi 3"),
        ("いづな落とし2", "Izuna Otoshi 2"),
        ("いづな落とし", "Izuna Otoshi"),
        ("美・サイレント投げ（着地）", "Bi Silent Nage (landing)"),
        ("美・サイレント投げ（相手）2", "Bi Silent Nage (P2) 2"),
        ("美・サイレント投げ（相手）", "Bi Silent Nage (P2)"),
        ("美・サイレント投げ", "Bi Silent Nage"),
        ("鬼はりて（相手）2", "Oniharite (P2) 2"),
        ("鬼はりて（相手）", "Oniharite (P2)"),
        ("鬼はりて", "Oniharite"),
        ("オリコン発動（空中）（終了）", "OC activation (air) (end)"),
        ("オリコン発動（空中）", "OC activation (air)"),
        ("オリコン発動（地上）", "OC activation (ground)"),
        ("オリコン", "Original Combo"),
        ("パワーMAX発動", "Power MAX activation"),
        ("パワー溜まった時の音", "Power full sound"),
        ("パワー溜め", "Power charge"),
        ("パワー増加量判定", "Power gain scaling"),
        ("近距離立ち", "Close standing "),
        ("遠距離立ち", "Far standing "),
        ("しゃがみ", "Crouching "),
        ("ジャンプ", "Jumping "),
        ("弱パンチ", "light punch"),
        ("中パンチ", "medium punch"),
        ("強パンチ", "heavy punch"),
        ("弱キック", "light kick"),
        ("中キック", "medium kick"),
        ("強キック", "heavy kick"),
        ("ガードキャンセル攻撃", "Guard cancel attack"),
        ("ガードキャンセル移動（前）", "Guard cancel forward"),
        ("ガードキャンセル移動（後）", "Guard cancel back"),
        ("カウンターヒットエフェクト発生", "Counter hit FX spawn"),
        ("カウンターヒット", "Counter hit"),
        ("ジャストディフェンスエフェクト", "Just Defend FX"),
        ("ジャストディフェンス入力", "Just Defend input"),
        ("ジャストディフェンス硬直時間", "Just Defend hitstop"),
        ("立ちジャストディフェンス", "Standing Just Defend"),
        ("しゃがみジャストディフェンス移行", "To crouch Just Defend"),
        ("しゃがみジャストディフェンス", "Crouch Just Defend"),
        ("空中ジャストディフェンス移行", "To air Just Defend"),
        ("空中ジャストディフェンス後", "After air Just Defend"),
        ("空中ジャストディフェンス", "Air Just Defend"),
        ("ブロッキング、ジャストディフェンスボイス", "Block / JD voice"),
        ("ブロッキングエフェクト", "Blocking FX"),
        ("ブロッキング入力", "Block input"),
        ("ブロッキング（立ち）（飛び道具）", "Standing block (vs projectile)"),
        ("ブロッキング（立ち）", "Standing block"),
        ("ブロッキング（屈）（飛び道具）", "Crouch block (vs projectile)"),
        ("ブロッキング（屈）", "Crouch block"),
        ("ブロッキング（空中）（飛び道具）", "Air block (vs projectile)"),
        ("ブロッキング（空中）", "Air block"),
        ("投げ（掴みモーション）", "Throw (grab motion)"),
        ("投げ抜け成功時ボイス", "Throw escape success voice"),
        ("投げぬけ・受身GPボーナス", "Throw escape / tech GP bonus"),
        ("イントロ（分岐）", "Intro (branch)"),
        ("イントロ（対さくら）", "Intro (vs Sakura)"),
        ("イントロ（対ダン）", "Intro (vs Dan)"),
        ("イントロ（対リョウ）2", "Intro (vs Ryo) 2"),
        ("イントロ（対リョウ）1", "Intro (vs Ryo) 1"),
        ("イントロ（通常）", "Intro (default)"),
        ("チームモードイントロ判定（自分交代時）", "Team mode intro (on tag in)"),
        ("チームモードイントロ判定（相手交代時）", "Team mode intro (opponent tag)"),
        ("勝ちポーズ（ファイネストKO）", "Win pose (Finest KO)"),
        ("勝ちポーズ3", "Win pose 3"),
        ("勝ちポーズ2", "Win pose 2"),
        ("勝ちポーズ1", "Win pose 1"),
        ("勝利ポーズ分岐", "Win pose branch"),
        ("敗北時ボーナス", "Defeat bonus"),
        ("エフェクト除去", "Remove effects"),
        ("状態判定", "State check"),
        ("ヒット管理", "Hit management"),
        ("コンボダメージ", "Combo damage"),
        ("コンボ制限", "Combo limit"),
        ("空中コンボ制限", "Air combo limit"),
        ("追い討ち", "Pursuit"),
        ("削りKO移行", "To chip KO"),
        ("削りKO", "Chip KO"),
        ("原作判別", "Source material check"),
        ("製作用関数表示", "Debug function display"),
        ("キャラ判別", "Character ID"),
        ("怒りゲージ", "Rage gauge"),
        ("超必KO時演出（CAPCOM）2", "Super KO presentation (CAPCOM) 2"),
        ("超必KO時演出（CAPCOM）1", "Super KO presentation (CAPCOM) 1"),
        ("超必KO時演出（SNK）", "Super KO presentation (SNK)"),
        ("ファイネストKO用勝利ポーズ判定", "Finest KO win pose check"),
        ("フィニッシュヒット判定", "Finish hit check"),
        ("パーフェクト判定", "Perfect check"),
        ("攻撃力変動判定", "Damage scaling check"),
        ("地上受身可能判定", "Ground recovery availability"),
        ("崩れダウン音", "Collapse down sound"),
        ("時間停止によるガード不能", "Unguardable during stop"),
        ("残像消去", "Clear afterimages"),
        ("食らい判定復活用", "Hurtbox restore"),
        ("食らい時グルーヴポイント増減", "GP change on getting hit"),
        ("ガード時グルーヴポイント増減", "GP change on guard"),
        ("グルーヴポイント初期数値＆時間による減少", "GP initial value and decay"),
        ("グルーヴポイント用ヘルパー", "Groove Point helper"),
        ("ボーナスメッセージアイコン表示", "Bonus message icons"),
        ("リバーサル判定1", "Reversal check 1"),
        ("ラウンド勝敗判定", "Round outcome"),
        ("ラウンド開始時等パワーリセット等", "Round start power reset"),
        ("ラウンド開始時音楽消去", "Clear music at round start"),
        ("上段ブロッキング移行", "To high guard"),
        ("下段ブロッキング移行", "To low guard"),
        ("空中ブロッキング移行", "To air guard"),
        ("空中ブロッキング後", "After air block"),
        ("地上ジャストディフェンス移行", "To ground JD"),
        ("燃焼、感電エフェクト継続処理", "Burn/shock FX tick"),
        ("燃焼エフェクト（消滅）", "Burn FX (end)"),
        ("燃焼エフェクト（ダウン）", "Burn FX (down)"),
        ("燃焼エフェクト（のけぞり）", "Burn FX (hitstun)"),
        ("燃焼エフェクト発生（ダウン）", "Burn FX spawn (down)"),
        ("燃焼エフェクト発生（のけぞり）", "Burn FX spawn (hitstun)"),
        ("感電エフェクト（ダウン）", "Shock FX (down)"),
        ("感電エフェクト（のけぞり）", "Shock FX (hitstun)"),
        ("感電エフェクト発生（ダウン）", "Shock FX spawn (down)"),
        ("感電エフェクト発生（のけぞり）", "Shock FX spawn (hitstun)"),
        ("やられ時にゲージ消去する相手動作の判定", "Opponent action that clears gauge when hit"),
        ("●捕食KO関連", "● Predator KO related"),
        ("クチャクチャ音1", "chew sound 1"),
        ("●捕食KO時に喘ぐ_最初の悲鳴", "● Predator KO gasp (first cry)"),
        ("●捕食KO時に喘ぐ", "● Predator KO gasp"),
        ("MAXコンボ数判別", "MAX combo count check"),
        ("コンボボーナス", "Combo bonus"),
        ("ヒットボーナス", "Hit bonus"),
        ("ファーストストライク判別", "First strike check"),
        ("空中投げアニメ", "Air throw anim"),
        ("空中復帰誘導", "Air recovery guidance"),
    ]
    # Bonus message icon lines: generic pattern
    FRAGMENTS = sorted(pairs, key=lambda x: -len(x[0]))


def translate_line(line: str) -> str:
    raw = line.rstrip("\r\n")
    ending = "\n" if line.endswith("\n") else (""
        if not line
        else "")
    if not raw.strip():
        return line
    st = raw.strip()
    if st in EXACT:
        # preserve leading whitespace style
        prefix = raw[: raw.index(st[0])] if raw else ""
        return prefix + EXACT[st] + ("\n" if line.endswith("\n") else "")
    # inline: strip leading ; for section headers
    if st.startswith(";") and re.search(r"[\u3040-\u30ff\u4e00-\u9fff]", st):
        out = raw
        for jp, en in FRAGMENTS:
            if jp in out:
                out = out.replace(jp, en)
        if re.search(r"[\u3040-\u30ff\u4e00-\u9fff]", out):
            # bonus icon lines — second pass with generic replacements
            out = _translate_bonus_icons(out)
        return out + ("\n" if line.endswith("\n") else "")
    # Size/Velocity inline (tab then ;comment)
    if "\t;" in raw and re.search(r"[\u3040-\u30ff\u4e00-\u9fff]", raw):
        out = raw
        for jp, en in FRAGMENTS:
            if jp in out:
                out = out.replace(jp, en)
        return out + ("\n" if line.endswith("\n") else "")
    return line


def _translate_bonus_icons(s: str) -> str:
    """Translate long bonus icon descriptions."""
    t = s
    t = t.replace("ボーナスメッセージアイコン（", "Bonus icon (")
    t = t.replace("）（一段目）", ") (row 1)")
    t = t.replace("）（二段目）", ") (row 2)")
    t = t.replace("）（三段目）", ") (row 3)")
    t = t.replace("）（四段目）", ") (row 4)")
    t = t.replace("）（五段目）", ") (row 5)")
    t = t.replace("）（六段目）", ") (row 6)")
    t = t.replace("）（七段目）", ") (row 7)")
    t = t.replace("MAXコンボボーナス", "MAX combo bonus")
    t = t.replace("カウンターヒット", "counter hit")
    t = t.replace("ガード系", "guard")
    t = t.replace("コンプリート", "complete")
    t = t.replace("テックヒット", "tech hit")
    t = t.replace("パーフェクト", "perfect")
    t = t.replace("ファーストアタック", "first attack")
    t = t.replace("フィニッシュ", "finish")
    t = t.replace("リバーサル", "reversal")
    t = t.replace("体力ボーナス", "vitality bonus")
    return t


def process_file(path: pathlib.Path) -> bool:
    raw = path.read_bytes()
    try:
        text = raw.decode(ENC)
    except UnicodeDecodeError:
        text = raw.decode("utf-8", errors="replace")
    lines = text.splitlines(keepends=True)
    out: list[str] = []
    changed = False
    for line in lines:
        nl = translate_line(line) if line else line
        if nl != line:
            changed = True
        out.append(nl)
    new_text = "".join(out)
    if changed:
        path.write_bytes(new_text.encode("utf-8"))
    return changed


def main() -> int:
    root = pathlib.Path(__file__).resolve().parents[1]
    _load_exact_blocks()
    _load_fragments()
    targets = [
        root / "cvsyuri.cns",
        root / "groove.cns",
        root / "cvs_common.cns",
        root / "cvsyuri.cmd",
        root / "config.txt",
    ]
    for p in targets:
        if not p.exists():
            print("skip missing", p, file=sys.stderr)
            continue
        if process_file(p):
            print("updated", p.relative_to(root))
        else:
            print("unchanged", p.relative_to(root))
    return 0


if __name__ == "__main__":
    print("This script was used for the initial English pass; see module docstring.", file=sys.stderr)
    raise SystemExit(0)
