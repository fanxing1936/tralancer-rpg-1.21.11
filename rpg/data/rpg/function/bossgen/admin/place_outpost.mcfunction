execute at @s positioned over motion_blocking_no_leaves run function rpg:bossgen/jacques/outpost_place_here
execute if score #place_ok rpg_bg matches 0 run tellraw @s ["",{"text":"〖圣殿前哨〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  周围 75×75 范围有未加载区块，请调高视距后重试。","color":"#9C9A94","bold":false,"italic":false}]
