# 每 4 刻一次（as 载体）：比较这次和上次的位置。
scoreboard players set @s rpg_lsh_mc 0
data modify storage rpg:display_mob pos set from entity @s Pos
execute store result score #x rpg_lsh run data get storage rpg:display_mob pos[0] 100
execute store result score #z rpg_lsh run data get storage rpg:display_mob pos[2] 100
scoreboard players operation #dx rpg_lsh = #x rpg_lsh
scoreboard players operation #dx rpg_lsh -= @s rpg_lsh_x
scoreboard players operation #dz rpg_lsh = #z rpg_lsh
scoreboard players operation #dz rpg_lsh -= @s rpg_lsh_z
scoreboard players operation @s rpg_lsh_x = #x rpg_lsh
scoreboard players operation @s rpg_lsh_z = #z rpg_lsh
scoreboard players operation #dx rpg_lsh *= #dx rpg_lsh
scoreboard players operation #dz rpg_lsh *= #dz rpg_lsh
scoreboard players operation #dx rpg_lsh += #dz rpg_lsh
execute store success score @s rpg_lsh_mv if score #dx rpg_lsh matches 64..
