kill @e[type=minecraft:marker,tag=rpg.bg.drop.jacques]
scoreboard players operation #chk_lair rpg_bg = #lair_jacques rpg_bg
function rpg:bossgen/flat/find
execute if score #fok rpg_bg matches 1 run return run function rpg:bossgen/b/jacques/omen_begin
scoreboard players add #retry_jacques rpg_bg 1
execute if score #retry_jacques rpg_bg matches 3.. run return run function rpg:bossgen/b/jacques/place_abort
scoreboard players set #st_jacques rpg_bg 1
scoreboard players set #tm_jacques rpg_bg 30
execute if score #retry_ov rpg_bg matches 1.. run scoreboard players operation #tm_jacques rpg_bg = #retry_ov rpg_bg
execute if score #item_jacques rpg_bg matches 1 run tellraw @s ["",{"text":"〖首领调度〗","color":"#C9A646","bold":true,"italic":false},{"text":"  附近暂时找不到足够的平地，30 秒后重试。","color":"#9C9A94","bold":false,"italic":false}]
