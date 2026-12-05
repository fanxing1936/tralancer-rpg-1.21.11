# 对方身上带着圣器：黑暗与失明落不下来，其余 debuff 减半。
execute at @s facing entity @e[tag=rpg.dm.cast,limit=1] feet run tp @s ^ ^ ^3
effect give @s minecraft:slowness 4 3 true
effect give @s minecraft:mining_fatigue 4 2 true
# 路西法终战借权适配（lucifer_final_borrow.py）
execute unless score #borrow_pct rpg_lub matches 1.. run function rpg:inquest/seal/ability/record_drown
execute unless score #borrow_pct rpg_lub matches 1.. run damage @s 17 minecraft:drown by @e[tag=rpg.dm.cast,limit=1]
execute if score #borrow_pct rpg_lub matches 1.. run function rpg:lucifer_boss/borrow/dmg {a10:170,t:"minecraft:drown"}
