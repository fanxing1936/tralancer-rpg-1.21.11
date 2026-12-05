scoreboard objectives add rpg_loc dummy
data modify storage rpg:locate m.d set value ""
execute unless dimension minecraft:overworld run return run function rpg:locate/abyss_line with storage rpg:locate m
execute store result score #px rpg_loc run data get entity @s Pos[0]
execute store result score #pz rpg_loc run data get entity @s Pos[2]
scoreboard players set #best rpg_loc 2440
scoreboard players operation #best rpg_loc -= #px rpg_loc
scoreboard players operation #best rpg_loc *= #best rpg_loc
scoreboard players set #t rpg_loc 1710
scoreboard players operation #t rpg_loc -= #pz rpg_loc
scoreboard players operation #t rpg_loc *= #t rpg_loc
scoreboard players operation #best rpg_loc += #t rpg_loc
function rpg:locate/dist
function rpg:locate/abyss_line with storage rpg:locate m
