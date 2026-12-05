# 每 4 刻一次（as 载体）：比较这次和上次的位置。
scoreboard players set @s rpg_lec_mc 0
data modify storage rpg:display_mob pos set from entity @s Pos
execute store result score #x rpg_lec run data get storage rpg:display_mob pos[0] 100
execute store result score #z rpg_lec run data get storage rpg:display_mob pos[2] 100
scoreboard players operation #dx rpg_lec = #x rpg_lec
scoreboard players operation #dx rpg_lec -= @s rpg_lec_x
scoreboard players operation #dz rpg_lec = #z rpg_lec
scoreboard players operation #dz rpg_lec -= @s rpg_lec_z
scoreboard players operation @s rpg_lec_x = #x rpg_lec
scoreboard players operation @s rpg_lec_z = #z rpg_lec
scoreboard players operation #dx rpg_lec *= #dx rpg_lec
scoreboard players operation #dz rpg_lec *= #dz rpg_lec
scoreboard players operation #dx rpg_lec += #dz rpg_lec
execute store success score @s rpg_lec_mv if score #dx rpg_lec matches 64..
