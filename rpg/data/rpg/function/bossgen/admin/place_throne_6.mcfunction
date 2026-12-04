execute at @s positioned over motion_blocking_no_leaves run function rpg:bossgen/throne/place_here_6
execute if score #place_ok rpg_bg matches 0 run tellraw @s ["",{"text":"〖罪之王座〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  北方 117×117 范围有未加载区块，请调高视距（≥10 区块）或稍向北走几步后重试。","color":"#9C9A94","bold":false,"italic":false}]
