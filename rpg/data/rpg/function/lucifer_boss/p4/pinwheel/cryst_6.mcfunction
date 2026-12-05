summon minecraft:marker ~ ~ ~ {Tags:["rpg.lub.crystal","rpg.lub.cr_new"]}
scoreboard players set @e[tag=rpg.lub.cr_new] rpg_lub_id 6
execute as @e[tag=rpg.lub.cr_new,limit=1] at @s run function rpg:lucifer_boss/p4/pinwheel/fx_cryst
tag @e[tag=rpg.lub.cr_new] remove rpg.lub.cr_new
