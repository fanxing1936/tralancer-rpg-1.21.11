scoreboard players operation #qid rpg_lub = @s rpg_lub_id
execute as @e[type=minecraft:armor_stand,tag=rpg.lub.qv_root] if score @s rpg_lub_id = #qid rpg_lub run function rpg:lucifer_vine/retract
tp @s ~ -256 ~
kill @s
