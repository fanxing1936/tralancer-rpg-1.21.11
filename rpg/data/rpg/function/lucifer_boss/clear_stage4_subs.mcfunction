execute as @e[tag=rpg.lub.unit] run function rpg:lucifer_boss/clear_unit
execute as @e[tag=rpg.lub.fly] run function rpg:lucifer_boss/clear_unit
execute as @e[tag=rpg.lub.mite] run function rpg:lucifer_boss/clear_unit
kill @e[type=minecraft:marker,tag=rpg.lub.vorb]
kill @e[type=minecraft:marker,tag=rpg.lub.vslug]
kill @e[type=minecraft:marker,tag=rpg.lub.pboom]
kill @e[type=minecraft:marker,tag=rpg.lub.crystal]
kill @e[tag=rpg.lub.bolt]
execute as @e[type=minecraft:marker,tag=rpg.lub.puddle] run function rpg:lucifer_boss/puddle/clear_one
function rpg:lufinal/fx/pull/end
function rpg:lufinal/fx/pinwheel/crystal_clear
function rpg:lufinal/pillars/clear
