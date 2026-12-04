execute as @e[type=minecraft:vindicator,tag=rpg.bg.jac_escort,tag=rpg.tg] run function rpg:tower_guard/ai/remove
execute as @e[type=minecraft:vindicator,tag=rpg.bg.jac_escort,tag=rpg.rg] run function rpg:royal_guard/ai/remove
execute as @e[type=minecraft:vindicator,tag=rpg.bg.jac_escort,tag=rpg.ei] run function rpg:end_illager/ai/remove
kill @e[tag=rpg.bg.jac_escort]
