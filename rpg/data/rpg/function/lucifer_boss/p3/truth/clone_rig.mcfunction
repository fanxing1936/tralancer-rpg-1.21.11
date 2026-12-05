tag @e[distance=..5] add rpg.lub.pre_s
function rpg:satan_heart/summon_clone
tag @e[distance=..4,tag=!rpg.lub.pre_s,type=!minecraft:player,type=!minecraft:item_display,type=!minecraft:text_display,type=!minecraft:block_display,limit=1,sort=nearest] add rpg.lub.rig_new
tag @e[distance=..6,tag=rpg.lub.pre_s] remove rpg.lub.pre_s
tag @e[tag=rpg.lub.rig_new] add rpg.lub.c_rig
execute as @e[tag=rpg.lub.rig_new] run data merge entity @s {Invulnerable:1b,NoAI:1b,Silent:1b,PersistenceRequired:1b}
scoreboard players operation @e[tag=rpg.lub.rig_new] rpg_lub_id = @s rpg_lub_id
tag @e[tag=rpg.lub.rig_new] remove rpg.lub.rig_new
