execute if score #fight rpg_ub matches 1 run return run function rpg:bossgen/b/usurper/spawn_busy
execute unless entity @e[type=minecraft:marker,tag=rpg.bg.drop.usurper] run return run function rpg:bossgen/b/usurper/omen_cancel
scoreboard players add #seq rpg_bg 1
scoreboard players operation #seq_usurper rpg_bg = #seq rpg_bg
scoreboard players set #nat_usurper rpg_bg 1
scoreboard players set #st_usurper rpg_bg 5
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.usurper,limit=1] run function rpg:bossgen/b/usurper/spawn_fx
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.usurper,limit=1] run function rpg:usurper_boss/summon
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.usurper,limit=1] run function rpg:bossgen/b/usurper/post_spawn
kill @e[type=minecraft:marker,tag=rpg.bg.drop.usurper]
