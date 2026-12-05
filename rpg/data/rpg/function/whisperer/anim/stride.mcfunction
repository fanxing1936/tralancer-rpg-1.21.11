# 每 4 刻一次（as 载体）：比较这次和上次的位置。
scoreboard players set @s rpg_lwh_mc 0
data modify storage rpg:display_mob pos set from entity @s Pos
execute store result score #x rpg_lwh run data get storage rpg:display_mob pos[0] 100
execute store result score #z rpg_lwh run data get storage rpg:display_mob pos[2] 100
scoreboard players operation #dx rpg_lwh = #x rpg_lwh
scoreboard players operation #dx rpg_lwh -= @s rpg_lwh_x
scoreboard players operation #dz rpg_lwh = #z rpg_lwh
scoreboard players operation #dz rpg_lwh -= @s rpg_lwh_z
scoreboard players operation @s rpg_lwh_x = #x rpg_lwh
scoreboard players operation @s rpg_lwh_z = #z rpg_lwh
scoreboard players operation #dx rpg_lwh *= #dx rpg_lwh
scoreboard players operation #dz rpg_lwh *= #dz rpg_lwh
scoreboard players operation #dx rpg_lwh += #dz rpg_lwh
execute store success score @s rpg_lwh_mv if score #dx rpg_lwh matches 64..
