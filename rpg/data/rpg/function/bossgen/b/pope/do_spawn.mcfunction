execute if score #stage rpg_pf matches 1.. run return run function rpg:bossgen/b/pope/spawn_busy
execute unless entity @e[type=minecraft:marker,tag=rpg.bg.drop.pope] run return run function rpg:bossgen/b/pope/omen_cancel
scoreboard players add #seq rpg_bg 1
scoreboard players operation #seq_pope rpg_bg = #seq rpg_bg
scoreboard players set #nat_pope rpg_bg 1
scoreboard players set #st_pope rpg_bg 5
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.pope,limit=1] run function rpg:bossgen/b/pope/spawn_fx
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.pope,limit=1] run function rpg:pope_fight/summon
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.pope,limit=1] run function rpg:bossgen/b/pope/post_spawn
kill @e[type=minecraft:marker,tag=rpg.bg.drop.pope]
