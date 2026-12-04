execute store result storage rpg:bossgen em.hp int 1 run scoreboard players get #em_hp5 rpg_bg
scoreboard players set #em_hp5 rpg_bg 0
scoreboard players set #em_exp5 rpg_bg 0
kill @e[type=minecraft:marker,tag=rpg.bg.ember.5]
execute at @e[type=minecraft:marker,tag=rpg.bg.throne.5,limit=1] run function rpg:bossgen/throne/resume_at_5
