# 每 4 刻一次（as 载体）：比较这次和上次的位置。
scoreboard players set @s rpg_llp_mc 0
data modify storage rpg:display_mob pos set from entity @s Pos
execute store result score #x rpg_llp run data get storage rpg:display_mob pos[0] 100
execute store result score #z rpg_llp run data get storage rpg:display_mob pos[2] 100
scoreboard players operation #dx rpg_llp = #x rpg_llp
scoreboard players operation #dx rpg_llp -= @s rpg_llp_x
scoreboard players operation #dz rpg_llp = #z rpg_llp
scoreboard players operation #dz rpg_llp -= @s rpg_llp_z
scoreboard players operation @s rpg_llp_x = #x rpg_llp
scoreboard players operation @s rpg_llp_z = #z rpg_llp
scoreboard players operation #dx rpg_llp *= #dx rpg_llp
scoreboard players operation #dz rpg_llp *= #dz rpg_llp
scoreboard players operation #dx rpg_llp += #dz rpg_llp
execute store success score @s rpg_llp_mv if score #dx rpg_llp matches 64..
