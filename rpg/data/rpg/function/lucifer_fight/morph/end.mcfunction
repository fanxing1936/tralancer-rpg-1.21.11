tag @s remove rpg.lu2f.morph
effect clear @s minecraft:resistance
function rpg:lucifer_fight/free
scoreboard players set @s rpg_l2_mc 30
scoreboard players set @s rpg_dm_cd 30
execute if entity @s[tag=rpg.lub] run function rpg:lucifer_boss/p2/fruit/init
