execute store result storage rpg:bossgen em.hp int 1 run scoreboard players get #em_hp6 rpg_bg
scoreboard players set #em_hp6 rpg_bg 0
scoreboard players set #em_exp6 rpg_bg 0
kill @e[type=minecraft:marker,tag=rpg.bg.ember.6]
execute at @e[type=minecraft:marker,tag=rpg.bg.throne.6,limit=1] run function rpg:bossgen/throne/resume_at_6
