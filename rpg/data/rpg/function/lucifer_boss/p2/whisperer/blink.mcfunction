scoreboard players operation #wid rpg_lub = @s rpg_lub_id
execute as @e[tag=rpg.lub.w_rig] if score @s rpg_lub_id = #wid rpg_lub at @s run function rpg:lufinal/fx/whisperer/blink
execute as @e[tag=rpg.lub.w_rig] if score @s rpg_lub_id = #wid rpg_lub at @s run function rpg:whisperer/anim/teleport
# 瞬移到目标玩家身后 2 格并藤缠 1.5 秒（30 刻属性定身）
tag @e[tag=rpg.unit.f,distance=..20,limit=1,sort=nearest] add rpg.lub.wtgt
execute at @e[tag=rpg.unit,tag=rpg.lub.wtgt,limit=1] rotated as @e[tag=rpg.unit,tag=rpg.lub.wtgt,limit=1] positioned ^ ^ ^-2 run tp @s ~ ~ ~
execute as @e[tag=rpg.lub.w_rig] if score @s rpg_lub_id = #wid rpg_lub at @s run function rpg:whisperer/anim/attack
execute as @e[tag=rpg.unit,tag=rpg.lub.wtgt] run function rpg:lucifer_boss/p2/whisperer/entangle
tag @e[tag=rpg.unit,tag=rpg.lub.wtgt] remove rpg.lub.wtgt
