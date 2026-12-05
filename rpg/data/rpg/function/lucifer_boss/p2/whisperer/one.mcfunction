execute store result score #nw rpg_lub if entity @e[tag=rpg.lub.whisp]
execute if score #nw rpg_lub matches 3.. run return 0
scoreboard players add #mid rpg_lub 1
summon minecraft:husk ~ ~ ~ {Silent:1b,PersistenceRequired:1b,Health:36f,Tags:["rpg.lub.whisp","rpg.lub.mob","rpg.lub.w_new"],attributes:[{id:"minecraft:max_health",base:36f},{id:"minecraft:attack_damage",base:5f},{id:"minecraft:movement_speed",base:0.25f}],active_effects:[{id:"minecraft:invisibility",duration:-1,amplifier:0,show_particles:0b}]}
scoreboard players operation @e[tag=rpg.lub.w_new] rpg_lub_id = #mid rpg_lub
scoreboard players set @e[tag=rpg.lub.w_new] rpg_lub_cd 60
execute as @e[tag=rpg.lub.w_new,limit=1] at @s run function rpg:lucifer_boss/p2/whisperer/rig
tag @e[tag=rpg.lub.w_new] remove rpg.lub.w_new
