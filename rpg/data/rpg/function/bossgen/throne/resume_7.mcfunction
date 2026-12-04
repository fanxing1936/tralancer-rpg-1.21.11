execute store result storage rpg:bossgen em.hp int 1 run scoreboard players get #em_hp7 rpg_bg
scoreboard players set #em_hp7 rpg_bg 0
scoreboard players set #em_exp7 rpg_bg 0
kill @e[type=minecraft:marker,tag=rpg.bg.ember.7]
execute at @e[type=minecraft:marker,tag=rpg.bg.throne.7,limit=1] run function rpg:bossgen/throne/resume_at_7
