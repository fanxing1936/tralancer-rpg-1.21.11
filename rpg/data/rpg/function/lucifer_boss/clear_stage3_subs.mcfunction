execute as @e[tag=rpg.lub.unit] run function rpg:lucifer_boss/clear_unit
execute as @e[tag=rpg.lub.fly] run function rpg:lucifer_boss/clear_unit
execute as @e[tag=rpg.lub.mite] run function rpg:lucifer_boss/clear_unit
execute as @e[type=minecraft:marker,tag=rpg.lub.rift_mk] run function rpg:lucifer_boss/p3/rift/close_mk
execute as @e[tag=rpg.lub.rift] run function rpg:lucifer_boss/clear_unit
function rpg:lucifer_boss/p3/truth/clear_clones
kill @e[type=minecraft:marker,tag=rpg.lub.trail]
kill @e[type=minecraft:marker,tag=rpg.lub.btgt]
kill @e[type=minecraft:marker,tag=rpg.lub.corrupt_c]
kill @e[type=minecraft:marker,tag=rpg.lub.apple]
kill @e[type=minecraft:item,tag=rpg.lub.apple_it]
function rpg:lufinal/fx/corrupt/end
function rpg:lufinal/fx/digest/off
function rpg:lufinal/fx/shadow_off
function rpg:lufinal/pillars/clear
