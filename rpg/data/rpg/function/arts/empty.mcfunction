# 手里没有镜像：第 6–8 格是空的（用户 2026-12-01「后面那几个栏空着就行」）；第 1–5、9 格空了就补
execute if score @s rpg_art_k matches 0 run return 0
execute store result score #sl rpg_art run data get entity @s SelectedItemSlot
execute if score #sl rpg_art matches 0..4 run return run function rpg:arts/mirror/all
execute if score #sl rpg_art matches 8 run return run function rpg:arts/mirror/all
scoreboard players set @s rpg_art_k 0
