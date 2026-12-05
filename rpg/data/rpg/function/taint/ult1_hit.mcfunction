# 身上带着圣器的人走另一条 —— 见 ult1_hit_holy。
execute if entity @s[tag=rpg.holy] run return run function rpg:taint/ult1_hit_holy
effect give @s minecraft:levitation 2 1 true
# 路西法终战借权适配（lucifer_final_borrow.py）
execute unless score #borrow_pct rpg_lub matches 1.. run function rpg:inquest/seal/ability/record_magic
execute unless score #borrow_pct rpg_lub matches 1.. run damage @s 18 minecraft:magic by @e[tag=rpg.dm.cast,limit=1]
execute if score #borrow_pct rpg_lub matches 1.. run function rpg:lucifer_boss/borrow/dmg {a10:180,t:"minecraft:magic"}
