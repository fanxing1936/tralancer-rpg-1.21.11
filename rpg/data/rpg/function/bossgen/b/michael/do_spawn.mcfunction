execute if score #fight rpg_mk matches 1 run return run function rpg:bossgen/b/michael/spawn_busy
execute unless entity @e[type=minecraft:marker,tag=rpg.bg.drop.michael] run return run function rpg:bossgen/b/michael/omen_cancel
scoreboard players add #seq rpg_bg 1
scoreboard players operation #seq_michael rpg_bg = #seq rpg_bg
scoreboard players set #nat_michael rpg_bg 1
scoreboard players set #st_michael rpg_bg 5
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.michael,limit=1] run function rpg:bossgen/b/michael/spawn_fx
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.michael,limit=1] run function rpg:michael_boss/summon
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.michael,limit=1] run function rpg:bossgen/b/michael/post_spawn
kill @e[type=minecraft:marker,tag=rpg.bg.drop.michael]
