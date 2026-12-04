execute if score @s rpg_dt matches 1.. run return 0
# 新手开局的黑屏里不结算魔化（add_onboard.py）
execute if entity @s[tag=rpg.ob.hold] run return 0
# 序章里不结算魔化（add_prologue.py）
execute if entity @s[tag=rpg.pr] run return 0
# 一次结算。魔器加、圣器减，两者都握着时互相抵消。
scoreboard players set @s rpg_taint_t 0

execute if entity @s[tag=rpg.pact] at @s run function rpg:pact/oath/step
# 圣痕期间沾不上任何东西 —— 反转过的人，脏不了。
execute if entity @s[scores={rpg_holy=1..}] run return 0

# 替死人偶要按「这一轮实际沾了多少」来还，所以先记一笔。
scoreboard players operation #t0 rpg_hud = @s rpg_taint
execute if entity @s[tag=rpg.h.devil_tag1] run scoreboard players add @s rpg_taint 2
execute if entity @s[tag=rpg.h.devil_weapon_tag1] run scoreboard players add @s rpg_taint 1
# 立约本身就是代价，但只是慢慢地渗：魔化主要来自动用力量和犯禁忌。
execute if entity @s[tag=rpg.pact] run function rpg:pact/seep
execute if entity @s[tag=rpg.holy] run scoreboard players remove @s rpg_taint 1
execute if entity @s[scores={rpg_taint=101..}] run scoreboard players set @s rpg_taint 100
# 旧约以律法抵消每次结算中的两点魔化。
execute if score @s rpg_lt_divine matches 1 run scoreboard players remove @s rpg_taint 2
execute if entity @s[scores={rpg_taint=..-1}] run scoreboard players set @s rpg_taint 0

# 身边立着替死人偶的话，这一轮沾上的由它承受。
scoreboard players operation #t1 rpg_hud = @s rpg_taint
scoreboard players operation #t1 rpg_hud -= #t0 rpg_hud
execute if score #t1 rpg_hud matches 1.. if entity @e[type=minecraft:allay,tag=rpg.doll,distance=..16,limit=1] run function rpg:taint/doll

# 原质 · 力（add_sephira.py）：圣力者沾上的魔化变成生命力损失与同化；魔力者魔化涨，魔力跟着涨
execute if score @s rpg_force matches 1 run function rpg:sephira/force/holy_taint
execute if score @s rpg_force matches 2..3 run function rpg:sephira/force/mana_taint

# 分档外显。低档只是身上泛起暗纹，越深越明显。
execute if entity @s[scores={rpg_taint=31..60}] at @s run particle dust{color:[0.63,0.39,0.41],scale:1} ~ ~1 ~ 0.35 0.6 0.35 0.01 4
execute if entity @s[scores={rpg_taint=61..90}] at @s run particle dust{color:[0.78,0.31,0.35],scale:1.2} ~ ~1 ~ 0.4 0.7 0.4 0.02 8
execute if entity @s[scores={rpg_taint=61..90}] at @s run particle sculk_soul ~ ~1.2 ~ 0.3 0.5 0.3 0.01 2

# 濒临魔化：力量上来了，但圣性之物开始灼手。
execute if entity @s[scores={rpg_taint=91..}] run effect give @s minecraft:strength 3 0 true
execute if entity @s[scores={rpg_taint=91..}] at @s run particle soul_fire_flame ~ ~1 ~ 0.4 0.7 0.4 0.01 6
execute if entity @s[scores={rpg_taint=91..},tag=rpg.holy] run damage @s 2 minecraft:magic
execute if entity @s[scores={rpg_taint=91..},tag=rpg.holy] run playsound minecraft:block.lava.extinguish player @s ~ ~ ~ 1 1.6

# 满值只报一次 —— 否则每两秒弹一遍标题，没人受得了。
execute if entity @s[scores={rpg_taint=100},tag=!rpg.taint.full] run function rpg:taint/full
execute if entity @s[scores={rpg_taint=..99},tag=rpg.taint.full] run tag @s remove rpg.taint.full

# 到顶之后每一拍都往下掉一步。借的是同一口时钟，不另起。
execute if entity @s[tag=rpg.taint.full] run function rpg:taint/fall
# 游戏指引：魔化档位提示与满魔化存活判定（add_guide_hooks.py）
execute if score @s rpg_ob matches 100 if score @s rpg_taint matches 30.. if entity @s[tag=!rpg.gd.t.taint30] run function rpg:guide/tip/taint30
execute if score @s rpg_ob matches 100 if score @s rpg_taint matches 60.. if entity @s[tag=!rpg.gd.t.taint60] run function rpg:guide/tip/taint60
execute if entity @s[tag=rpg.gd.was_full,tag=!rpg.taint.full,scores={rpg_taint=..99}] unless entity @e[type=minecraft:vindicator,tag=rpg.advent,distance=..48] run function rpg:guide/hooks/taint_survived
