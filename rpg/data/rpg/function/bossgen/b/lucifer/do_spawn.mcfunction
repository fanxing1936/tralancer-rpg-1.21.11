execute if score #fight rpg_lub matches 1 run return run function rpg:bossgen/b/lucifer/spawn_busy
execute unless entity @e[type=minecraft:marker,tag=rpg.bg.drop.lucifer] run return run function rpg:bossgen/b/lucifer/omen_cancel
scoreboard players add #seq rpg_bg 1
scoreboard players operation #seq_lucifer rpg_bg = #seq rpg_bg
scoreboard players set #nat_lucifer rpg_bg 1
scoreboard players set #st_lucifer rpg_bg 5
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.lucifer,limit=1] run function rpg:bossgen/b/lucifer/spawn_fx
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.lucifer,limit=1] run function rpg:lucifer_boss/summon
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.lucifer,limit=1] run function rpg:bossgen/b/lucifer/post_spawn
kill @e[type=minecraft:marker,tag=rpg.bg.drop.lucifer]
