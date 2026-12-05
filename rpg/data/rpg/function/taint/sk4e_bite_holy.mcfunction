# 对方身上带着圣器：黑暗与失明落不下来，其余 debuff 减半。
effect give @s minecraft:hunger 5 3 true
# 路西法终战借权适配（lucifer_final_borrow.py）
execute unless score #borrow_pct rpg_lub matches 1.. run function rpg:inquest/seal/ability/record_magic
execute unless score #borrow_pct rpg_lub matches 1.. run damage @s 11 minecraft:magic by @e[tag=rpg.dm.cast,limit=1]
execute if score #borrow_pct rpg_lub matches 1.. run function rpg:lucifer_boss/borrow/dmg {a10:110,t:"minecraft:magic"}
effect give @e[tag=rpg.dm.cast,limit=1] minecraft:instant_health 1 1 true
