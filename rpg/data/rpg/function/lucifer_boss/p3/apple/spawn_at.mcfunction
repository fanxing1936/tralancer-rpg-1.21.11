summon minecraft:marker ~ ~ ~ {Tags:["rpg.lub.apple","rpg.lub.ap_new"]}
summon minecraft:item ~ ~0.4 ~ {PickupDelay:32767s,Age:-32768s,Invulnerable:1b,NoGravity:1b,Tags:["rpg.lub.apple_it"],Item:{id:"minecraft:golden_apple",count:1}}
scoreboard players set @e[tag=rpg.lub.ap_new] rpg_lub_t 400
execute as @e[tag=rpg.lub.ap_new,limit=1] at @s run function rpg:lucifer_boss/p3/apple/fx_land
tag @e[tag=rpg.lub.ap_new] remove rpg.lub.ap_new
execute as @e[type=minecraft:player,gamemode=!spectator,gamemode=!creative,distance=..96] run function rpg:lufinal/say/u09
function rpg:lucifer_boss/vo/l16
