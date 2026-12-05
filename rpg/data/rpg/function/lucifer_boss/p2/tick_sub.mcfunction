execute if entity @e[tag=rpg.lub.qvine,limit=1] as @e[tag=rpg.lub.qvine] at @s run function rpg:lucifer_boss/p2/qvine/tick_one
execute if entity @e[type=minecraft:armor_stand,tag=rpg.lub.qv_root,limit=1] as @e[type=minecraft:armor_stand,tag=rpg.lub.qv_root] run function rpg:lucifer_boss/p2/qvine/root_check
execute if entity @e[type=minecraft:marker,tag=rpg.lub.quill,limit=1] as @e[type=minecraft:marker,tag=rpg.lub.quill] at @s run function rpg:lucifer_boss/p2/quill/step
execute if entity @e[tag=rpg.lub.whisp,limit=1] as @e[tag=rpg.lub.whisp] at @s run function rpg:lucifer_boss/p2/whisperer/tick_one
execute if entity @e[tag=rpg.lub.w_rig,limit=1] as @e[tag=rpg.lub.w_rig] run function rpg:lucifer_boss/p2/whisperer/rig_sync
execute if entity @e[tag=rpg.lub.leap,limit=1] as @e[tag=rpg.lub.leap] at @s run function rpg:lucifer_boss/p2/leaper/tick_one
execute if entity @e[tag=rpg.lub.l_rig,limit=1] as @e[tag=rpg.lub.l_rig] run function rpg:lucifer_boss/p2/leaper/rig_sync
execute if entity @e[type=minecraft:marker,tag=rpg.lub.seed,limit=1] as @e[type=minecraft:marker,tag=rpg.lub.seed] at @s run function rpg:lucifer_boss/p2/seed/tick_one
execute if entity @e[type=minecraft:marker,tag=rpg.lub.cloud,limit=1] as @e[type=minecraft:marker,tag=rpg.lub.cloud] at @s run function rpg:lucifer_boss/p2/cloud/tick_one
function rpg:lucifer_boss/p2/fruit/tick
