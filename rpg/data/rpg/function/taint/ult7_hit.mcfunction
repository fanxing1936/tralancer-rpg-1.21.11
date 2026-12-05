# 身上带着圣器的人走另一条 —— 见 ult7_hit_holy。
execute if entity @s[tag=rpg.holy] run return run function rpg:taint/ult7_hit_holy
xp add @s -80 points
effect give @s minecraft:slowness 5 2 true
# 路西法终战借权适配（lucifer_final_borrow.py）
execute unless score #borrow_pct rpg_lub matches 1.. run function rpg:inquest/seal/ability/record_magic
execute unless score #borrow_pct rpg_lub matches 1.. run damage @s 24 minecraft:magic by @e[tag=rpg.dm.cast,limit=1]
execute if score #borrow_pct rpg_lub matches 1.. run function rpg:lucifer_boss/borrow/dmg {a10:240,t:"minecraft:magic"}
