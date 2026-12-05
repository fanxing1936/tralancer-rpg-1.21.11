summon minecraft:marker ~ ~ ~ {Tags:["rpg.lub.pboom","rpg.lub.pb_new"]}
execute if score #m4_active rpg_lub matches 0 run scoreboard players set @e[tag=rpg.lub.pb_new] rpg_lub_t 20
execute if score #m4_active rpg_lub matches 1 run scoreboard players set @e[tag=rpg.lub.pb_new] rpg_lub_t 40
execute as @e[tag=rpg.lub.pb_new,limit=1] at @s run function rpg:lucifer_boss/p4/pull/fx_warn
tag @e[tag=rpg.lub.pb_new] remove rpg.lub.pb_new
