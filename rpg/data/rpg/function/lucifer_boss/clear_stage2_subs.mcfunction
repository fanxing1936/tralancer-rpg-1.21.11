execute as @e[tag=rpg.lub.unit] run function rpg:lucifer_boss/clear_unit
execute as @e[tag=rpg.lub.fly] run function rpg:lucifer_boss/clear_unit
execute as @e[tag=rpg.lub.mob] run function rpg:lucifer_boss/clear_unit
execute as @e[type=minecraft:armor_stand,tag=rpg.lub.qv_root] run function rpg:lucifer_vine/clear
execute as @e[tag=rpg.lub.qvine] run function rpg:lucifer_boss/clear_unit
execute as @e[tag=rpg.lub.w_rig] run function rpg:lucifer_boss/clear_unit
execute as @e[tag=rpg.lub.whisp] run function rpg:lucifer_boss/clear_unit
execute as @e[tag=rpg.lub.l_rig] run function rpg:lucifer_boss/clear_unit
execute as @e[tag=rpg.lub.leap] run function rpg:lucifer_boss/clear_unit
execute as @e[tag=rpg.lub.fruit_hit] run function rpg:lucifer_boss/clear_unit
kill @e[type=minecraft:marker,tag=rpg.lub.star]
kill @e[type=minecraft:marker,tag=rpg.lub.quill]
kill @e[type=minecraft:marker,tag=rpg.lub.seed]
kill @e[type=minecraft:marker,tag=rpg.lub.cloud]
kill @e[type=minecraft:marker,tag=rpg.lub.fdrop]
kill @e[tag=rpg.lub.sword]
kill @e[type=minecraft:marker,tag=rpg.lub.thorn]
scoreboard players set #ripe_lord rpg_lub 0
scoreboard players set #ripe_t rpg_lub 0
function rpg:lufinal/fruit/clear
function rpg:lufinal/pillars/clear
