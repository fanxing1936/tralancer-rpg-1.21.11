scoreboard players add #cid rpg_lub 1
summon minecraft:vindicator ~ ~ ~ {NoAI:1b,Silent:1b,PersistenceRequired:1b,Health:100f,Tags:["rpg.lub.clone_hit","rpg.lub.mob","rpg.lub.cl_new"],attributes:[{id:"minecraft:max_health",base:100f},{id:"minecraft:scale",base:2.4f}],active_effects:[{id:"minecraft:invisibility",duration:-1,amplifier:0,show_particles:0b}]}
scoreboard players operation @e[tag=rpg.lub.cl_new] rpg_lub_id = #cid rpg_lub
execute as @e[tag=rpg.lub.cl_new,limit=1] at @s run function rpg:lucifer_boss/p3/truth/clone_rig
execute as @e[tag=rpg.lub.cl_new,limit=1] at @s run function rpg:lucifer_boss/p3/truth/fx_in
tag @e[tag=rpg.lub.cl_new] remove rpg.lub.cl_new
