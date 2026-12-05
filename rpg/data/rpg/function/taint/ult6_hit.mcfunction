# 身上带着圣器的人走另一条 —— 见 ult6_hit_holy。
execute if entity @s[tag=rpg.holy] run return run function rpg:taint/ult6_hit_holy
execute at @s facing entity @e[tag=rpg.dm.cast,limit=1] feet run tp @s ^ ^ ^2.5
effect give @s minecraft:slowness 7 4 true
effect give @s minecraft:weakness 7 2 true
effect give @s minecraft:nausea 8 0 true
# 路西法终战借权适配（lucifer_final_borrow.py）
execute unless score #borrow_pct rpg_lub matches 1.. run function rpg:inquest/seal/ability/record_magic
execute unless score #borrow_pct rpg_lub matches 1.. run damage @s 17 minecraft:magic by @e[tag=rpg.dm.cast,limit=1]
execute if score #borrow_pct rpg_lub matches 1.. run function rpg:lucifer_boss/borrow/dmg {a10:170,t:"minecraft:magic"}
effect give @e[tag=rpg.dm.cast,limit=1] minecraft:instant_health 1 0 true
