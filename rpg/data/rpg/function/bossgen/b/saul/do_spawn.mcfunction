execute if score #fight rpg_sl matches 1 run return run function rpg:bossgen/b/saul/spawn_busy
execute unless entity @e[type=minecraft:marker,tag=rpg.bg.drop.saul] run return run function rpg:bossgen/b/saul/omen_cancel
scoreboard players add #seq rpg_bg 1
scoreboard players operation #seq_saul rpg_bg = #seq rpg_bg
scoreboard players set #nat_saul rpg_bg 1
scoreboard players set #st_saul rpg_bg 5
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.saul,limit=1] run function rpg:bossgen/b/saul/spawn_fx
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.saul,limit=1] run function rpg:saul_boss/summon
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.saul,limit=1] run function rpg:bossgen/b/saul/post_spawn
kill @e[type=minecraft:marker,tag=rpg.bg.drop.saul]
