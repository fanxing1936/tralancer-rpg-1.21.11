execute as @e[tag=rpg.unit.f,distance=..24,limit=1,sort=nearest] run function rpg:lucifer_boss/p2/qvine/store_tgt
function rpg:lufinal/fx/quill/fire with storage rpg:lub_m m
execute positioned ~ ~1.4 ~ facing entity @e[tag=rpg.unit.f,distance=..24,limit=1,sort=nearest] eyes run summon minecraft:marker ~ ~ ~ {Tags:["rpg.lub.quill","rpg.lub.q_new"]}
execute as @e[type=minecraft:marker,tag=rpg.lub.q_new] at @s facing entity @e[tag=rpg.unit.f,distance=..24,limit=1,sort=nearest] eyes run tp @s ~ ~ ~ ~ ~
scoreboard players set @e[type=minecraft:marker,tag=rpg.lub.q_new] rpg_lub_t 24
tag @e[type=minecraft:marker,tag=rpg.lub.q_new] remove rpg.lub.q_new
