scoreboard players set @s rpg_lub_st 1
scoreboard players set @s rpg_lub_sk 47
scoreboard players set @s rpg_lub_t 0
data merge entity @s {NoAI:1b}
execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:eschaton/anim/laser_pinwheel
kill @e[type=minecraft:marker,tag=rpg.lub.crystal]
function rpg:lufinal/fx/pinwheel/crystal_clear
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~16 ~ ~0 run function rpg:lucifer_boss/p4/pinwheel/cryst_1
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~8 ~ ~14 run function rpg:lucifer_boss/p4/pinwheel/cryst_2
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~-8 ~ ~14 run function rpg:lucifer_boss/p4/pinwheel/cryst_3
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~-16 ~ ~0 run function rpg:lucifer_boss/p4/pinwheel/cryst_4
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~-8 ~ ~-14 run function rpg:lucifer_boss/p4/pinwheel/cryst_5
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~8 ~ ~-14 run function rpg:lucifer_boss/p4/pinwheel/cryst_6
