# 身上带着圣器的人走另一条 —— 见 sk7e_prison_holy。
execute if entity @s[tag=rpg.holy] run return run function rpg:taint/sk7e_prison_holy
effect give @s minecraft:slowness 3 255 true
effect give @s minecraft:glowing 6 0 true
# 路西法终战借权适配（lucifer_final_borrow.py）
execute unless score #borrow_pct rpg_lub matches 1.. run function rpg:inquest/seal/ability/record_magic
execute unless score #borrow_pct rpg_lub matches 1.. run damage @s 5 minecraft:magic by @e[tag=rpg.dm.cast,limit=1]
execute if score #borrow_pct rpg_lub matches 1.. run function rpg:lucifer_boss/borrow/dmg {a10:50,t:"minecraft:magic"}
