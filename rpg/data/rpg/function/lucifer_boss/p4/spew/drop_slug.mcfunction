summon minecraft:marker ~ ~ ~ {Tags:["rpg.lub.vslug","rpg.lub.vs_new"]}
scoreboard players set @e[tag=rpg.lub.vs_new] rpg_lub_t 20
execute as @e[tag=rpg.lub.vs_new,limit=1] at @s run function rpg:lucifer_boss/p4/spew/fx_slug
tag @e[tag=rpg.lub.vs_new] remove rpg.lub.vs_new
