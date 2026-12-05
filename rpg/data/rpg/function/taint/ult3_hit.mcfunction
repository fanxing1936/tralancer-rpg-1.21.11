# 身上带着圣器的人走另一条 —— 见 ult3_hit_holy。
execute if entity @s[tag=rpg.holy] run return run function rpg:taint/ult3_hit_holy
effect give @s minecraft:wither 8 1 true
# 路西法终战借权适配（lucifer_final_borrow.py）
execute unless score #borrow_pct rpg_lub matches 1.. run function rpg:inquest/seal/ability/record_magic
execute unless score #borrow_pct rpg_lub matches 1.. run damage @s 20 minecraft:magic by @e[tag=rpg.dm.cast,limit=1]
execute if score #borrow_pct rpg_lub matches 1.. run function rpg:lucifer_boss/borrow/dmg {a10:200,t:"minecraft:magic"}
particle soul ~ ~1 ~ 0.35 0.5 0.35 0.06 24 normal
effect give @e[tag=rpg.dm.cast,limit=1] minecraft:instant_health 1 0 true
