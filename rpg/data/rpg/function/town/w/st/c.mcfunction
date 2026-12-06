# 地标门前（as/at 它）：贴地，变成复活点锚（标题、见闻录按 rpg_tw_id）；孤堡门前放站岗的
execute positioned ~ 0 ~ positioned over motion_blocking_no_leaves run tp @s ~ ~ ~
tag @s remove rpg.st.c
tag @s add rpg.tw.a
tag @s add rpg.tw.c
tag @s add rpg.tw.lm
execute store result score @s rpg_tw_id run data get entity @s data.i
execute if data entity @s {data:{k:"lone_fort"}} at @s run function rpg:town/lm/fort
