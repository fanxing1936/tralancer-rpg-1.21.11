data merge entity @s {Invulnerable:0b}
execute store result score #tr_real rpg_lub run random value 1..3
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~14 ~ ~ run function rpg:lucifer_boss/p3/truth/slot1
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~-7 ~ ~12 run function rpg:lucifer_boss/p3/truth/slot2
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~-7 ~ ~-12 run function rpg:lucifer_boss/p3/truth/slot3
scoreboard players set #truth_t rpg_lub 240
tp @e[tag=rpg.lub.rig,limit=1] @s
execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:satan_heart/anim/emerge
function rpg:lufinal/fx/shadow_on
