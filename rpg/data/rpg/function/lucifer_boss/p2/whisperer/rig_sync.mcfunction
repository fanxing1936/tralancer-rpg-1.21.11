scoreboard players operation #wid rpg_lub = @s rpg_lub_id
tag @s add rpg.lub.rs_cur
scoreboard players set #found rpg_lub 0
execute as @e[tag=rpg.lub.whisp] if score @s rpg_lub_id = #wid rpg_lub at @s run function rpg:lucifer_boss/p2/rig_tp_cur
tag @s remove rpg.lub.rs_cur
execute if score #found rpg_lub matches 0 run function rpg:lucifer_boss/clear_unit
