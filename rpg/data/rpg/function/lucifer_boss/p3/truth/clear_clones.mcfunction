execute as @e[tag=rpg.lub.c_rig] run function rpg:lucifer_boss/clear_unit
execute as @e[tag=rpg.lub.clone_hit] run function rpg:lucifer_boss/clear_unit
scoreboard players set #truth_t rpg_lub 0
execute as @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] at @s run function rpg:lufinal/fx/shadow_off
