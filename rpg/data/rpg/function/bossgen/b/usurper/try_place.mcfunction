kill @e[type=minecraft:marker,tag=rpg.bg.drop.usurper]
scoreboard players operation #chk_lair rpg_bg = #lair_usurper rpg_bg
function rpg:bossgen/flat/find
execute if score #fok rpg_bg matches 1 run return run function rpg:bossgen/b/usurper/omen_begin
scoreboard players add #retry_usurper rpg_bg 1
execute if score #retry_usurper rpg_bg matches 3.. run return run function rpg:bossgen/b/usurper/place_abort
scoreboard players set #st_usurper rpg_bg 1
scoreboard players set #tm_usurper rpg_bg 30
execute if score #retry_ov rpg_bg matches 1.. run scoreboard players operation #tm_usurper rpg_bg = #retry_ov rpg_bg
execute if score #item_usurper rpg_bg matches 1 run tellraw @s ["",{"text":"〖首领调度〗","color":"#C9A646","bold":true,"italic":false},{"text":"  附近暂时找不到足够的平地，30 秒后重试。","color":"#9C9A94","bold":false,"italic":false}]
