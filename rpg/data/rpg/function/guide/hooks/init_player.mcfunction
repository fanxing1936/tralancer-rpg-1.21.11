# 首次进入指引触发系统（as 玩家）：老存档静默屏蔽已越过的提示，再同步已达成节点
execute if entity @s[tag=rpg.gd.h_init] run return 0
tag @s add rpg.gd.h_init
scoreboard players set #vet rpg_gd 0
execute if score @s rpg_ob matches 100 if score @s rpg_sef matches 2.. run scoreboard players set #vet rpg_gd 1
execute if score @s rpg_ob matches 100 if score @s rpg_tl_gift matches 1.. run scoreboard players set #vet rpg_gd 1
execute if score @s rpg_ob matches 100 if score @s rpg_el_kill matches 1.. run scoreboard players set #vet rpg_gd 1
execute if score @s rpg_ob matches 100 if score @s rpg_ex_rites matches 1.. run scoreboard players set #vet rpg_gd 1
execute if score @s rpg_ob matches 100 if score @s rpg_bt_total matches 1.. run scoreboard players set #vet rpg_gd 1
execute if score @s rpg_ob matches 100 if score @s rpg_xb_n matches 5.. run scoreboard players set #vet rpg_gd 1
execute if score #vet rpg_gd matches 1 run function rpg:guide/hooks/suppress_veteran
function rpg:guide/hooks/sync_one
