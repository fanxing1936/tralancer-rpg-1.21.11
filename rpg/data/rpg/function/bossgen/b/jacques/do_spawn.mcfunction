execute if score #fight rpg_jq matches 1 run return run function rpg:bossgen/b/jacques/spawn_busy
execute unless entity @e[type=minecraft:marker,tag=rpg.bg.drop.jacques] run return run function rpg:bossgen/b/jacques/omen_cancel
scoreboard players add #seq rpg_bg 1
scoreboard players operation #seq_jacques rpg_bg = #seq rpg_bg
scoreboard players set #nat_jacques rpg_bg 1
scoreboard players set #st_jacques rpg_bg 5
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.jacques,limit=1] run function rpg:bossgen/b/jacques/spawn_fx
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.jacques,limit=1] run function rpg:jacques_boss/summon
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.jacques,limit=1] run function rpg:bossgen/b/jacques/post_spawn
kill @e[type=minecraft:marker,tag=rpg.bg.drop.jacques]
