# 携圣器亲历这一招，记下一份不可重复的罪证。
execute if entity @s[tag=rpg.advent] at @s as @e[tag=rpg.unit.ns,tag=rpg.holy,distance=..18] run function rpg:inquest/clue/3_2
execute at @s as @e[tag=rpg.unit.f,distance=..14] run function rpg:hud/demon/m12
# 沉眠 —— 怠惰不杀你，它只让你抬不起手。
playsound minecraft:entity.warden.heartbeat hostile @a[distance=..32] ~ ~ ~ 1 0.5
particle sculk_soul ~ ~1 ~ 3 1 3 0.05 70
execute as @e[tag=rpg.unit.f,distance=..7] run function rpg:taint/sk3b_sleep
# 亚巴顿外观（add_abaddon_model.py）
execute if entity @s[tag=rpg.ab] run function rpg:abaddon/skill/sk3_2
