# 携圣器亲历这一招，记下一份不可重复的罪证。
execute if entity @s[tag=rpg.advent] at @s as @e[tag=rpg.unit.ns,tag=rpg.holy,distance=..18] run function rpg:inquest/clue/4_4
execute at @s as @e[tag=rpg.unit.f,distance=..14] run function rpg:hud/demon/m19
# 腐宴 —— 宴席先腐烂，宾客才知道自己已经坐在盘中。
playsound minecraft:entity.generic.eat hostile @a[distance=..32] ~ ~ ~ 1 0.45
playsound minecraft:block.composter.fill_success hostile @a[distance=..28] ~ ~ ~ 1 0.55
particle spore_blossom_air ~ ~1.4 ~ 4 1.5 4 0.08 80
particle mycelium ~ ~0.8 ~ 4 1 4 0.16 80
execute as @e[tag=rpg.unit.f,distance=..8] run function rpg:taint/sk4d_feast
# 别西卜外观（add_beelzebub.py）
execute if entity @s[tag=rpg.bz] run function rpg:beelzebub/skill/sk4_4
