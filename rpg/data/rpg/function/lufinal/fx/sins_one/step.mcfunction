scoreboard players set #on rpg_luf_life 1
# 七罪归一：第 lord 柱的光链汇向冠冕（as/at BOSS，宏 lord）
$execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function rpg:lufinal/pillars/chain/$(lord)
$function rpg:lufinal/fx/sins_one/glow/$(lord)
