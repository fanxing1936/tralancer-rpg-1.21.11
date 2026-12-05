execute store result storage rpg:lub_m m.x int 1 run data get entity @s Pos[0] 1
execute store result storage rpg:lub_m m.z int 1 run data get entity @s Pos[2] 1
data modify storage rpg:lub_m m.r set value 3
data modify storage rpg:lub_m m.t set value 40
summon minecraft:marker ~ ~ ~ {Tags:["rpg.lub.seed","rpg.lub.sd_new"]}
scoreboard players set @e[tag=rpg.lub.sd_new] rpg_lub_t 40
tag @e[tag=rpg.lub.sd_new] remove rpg.lub.sd_new
execute as @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] at @s run function rpg:lufinal/fx/seed/throw with storage rpg:lub_m m
function rpg:lufinal/fx/warn_circle with storage rpg:lub_m m
