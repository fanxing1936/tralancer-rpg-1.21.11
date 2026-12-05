execute if entity @e[type=minecraft:marker,tag=rpg.lub.trail,limit=1] as @e[type=minecraft:marker,tag=rpg.lub.trail] at @s run function rpg:lucifer_boss/p3/trail/tick_one
execute if entity @e[type=minecraft:marker,tag=rpg.lub.rift_mk,limit=1] as @e[type=minecraft:marker,tag=rpg.lub.rift_mk] at @s run function rpg:lucifer_boss/p3/rift/tick_mk
execute if entity @e[tag=rpg.lub.clone_hit,limit=1] as @e[tag=rpg.lub.clone_hit] at @s run function rpg:lucifer_boss/p3/truth/check_clone
execute if score #truth_t rpg_lub matches 1.. run scoreboard players remove #truth_t rpg_lub 1
execute if score #truth_t rpg_lub matches 1.. unless entity @e[tag=rpg.lub.clone_hit] run function rpg:lucifer_boss/p3/truth/clear_clones
execute if score #truth_t rpg_lub matches 0 if entity @e[tag=rpg.lub.clone_hit] run function rpg:lucifer_boss/p3/truth/clear_clones
scoreboard players remove #apple_t rpg_lub 1
execute if score #apple_t rpg_lub matches ..0 run function rpg:lucifer_boss/p3/apple/drop
execute if entity @e[type=minecraft:marker,tag=rpg.lub.apple,limit=1] as @e[type=minecraft:marker,tag=rpg.lub.apple] at @s run function rpg:lucifer_boss/p3/apple/tick_one
execute if entity @e[type=minecraft:marker,tag=rpg.lub.puddle,limit=1] as @e[type=minecraft:marker,tag=rpg.lub.puddle] at @s run function rpg:lucifer_boss/puddle/tick_one
