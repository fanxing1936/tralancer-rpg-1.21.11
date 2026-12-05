# 身上带着圣器的人走另一条 —— 见 sk5e_surge_holy。
execute if entity @s[tag=rpg.holy] run return run function rpg:taint/sk5e_surge_holy
execute facing entity @e[tag=rpg.dm.cast,limit=1] feet run tp @s ^ ^ ^-2.8
effect give @s minecraft:poison 6 1 true
# 路西法终战借权适配（lucifer_final_borrow.py）
execute unless score #borrow_pct rpg_lub matches 1.. run function rpg:inquest/seal/ability/record_magic
execute unless score #borrow_pct rpg_lub matches 1.. run damage @s 7 minecraft:magic by @e[tag=rpg.dm.cast,limit=1]
execute if score #borrow_pct rpg_lub matches 1.. run function rpg:lucifer_boss/borrow/dmg {a10:70,t:"minecraft:magic"}
