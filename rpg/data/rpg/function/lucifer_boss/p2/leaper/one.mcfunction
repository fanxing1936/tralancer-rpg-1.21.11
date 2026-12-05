execute store result score #nl rpg_lub if entity @e[tag=rpg.lub.leap]
execute if score #nl rpg_lub matches 1.. run return 0
scoreboard players add #mid rpg_lub 1
summon minecraft:husk ~ ~ ~ {Silent:1b,PersistenceRequired:1b,Health:80f,Tags:["rpg.lub.leap","rpg.lub.mob","rpg.lub.l_new"],attributes:[{id:"minecraft:max_health",base:80f},{id:"minecraft:attack_damage",base:7f},{id:"minecraft:scale",base:1.4f},{id:"minecraft:knockback_resistance",base:0.6f}],active_effects:[{id:"minecraft:invisibility",duration:-1,amplifier:0,show_particles:0b}]}
scoreboard players operation @e[tag=rpg.lub.l_new] rpg_lub_id = #mid rpg_lub
scoreboard players set @e[tag=rpg.lub.l_new] rpg_lub_cd 70
scoreboard players set @e[tag=rpg.lub.l_new] rpg_lub_t 0
execute as @e[tag=rpg.lub.l_new,limit=1] at @s run function rpg:lucifer_boss/p2/leaper/rig
tag @e[tag=rpg.lub.l_new] remove rpg.lub.l_new
