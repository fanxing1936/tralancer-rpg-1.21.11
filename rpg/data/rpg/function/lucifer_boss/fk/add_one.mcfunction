kill @e[type=minecraft:item_display,tag=rpg.lub.nprobe]
execute at @s run summon minecraft:item_display ~ ~ ~ {Tags:["rpg.lub.nprobe"]}
loot replace entity @e[type=minecraft:item_display,tag=rpg.lub.nprobe,limit=1] contents loot rpg:lufinal/player_name
data modify storage rpg:lufinal fk.cur set from entity @e[type=minecraft:item_display,tag=rpg.lub.nprobe,limit=1] item.components."minecraft:profile".name
kill @e[type=minecraft:item_display,tag=rpg.lub.nprobe]
execute if score #fk_cnt rpg_lub matches 0 run function rpg:lucifer_boss/fk/set_first with storage rpg:lufinal fk
execute if score #fk_cnt rpg_lub matches 1.. run function rpg:lucifer_boss/fk/append_next with storage rpg:lufinal fk
scoreboard players add #fk_cnt rpg_lub 1
