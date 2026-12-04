execute store result storage rpg:bossgen em.hp int 1 run scoreboard players get #em_hp3 rpg_bg
scoreboard players set #em_hp3 rpg_bg 0
scoreboard players set #em_exp3 rpg_bg 0
kill @e[type=minecraft:marker,tag=rpg.bg.ember.3]
execute at @e[type=minecraft:marker,tag=rpg.bg.throne.3,limit=1] run function rpg:bossgen/throne/resume_at_3
