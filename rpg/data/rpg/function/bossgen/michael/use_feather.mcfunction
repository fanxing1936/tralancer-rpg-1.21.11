advancement revoke @s only rpg:bossgen/use_feather
execute if entity @s[tag=rpg.art.on] unless items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{k:9}}] run return 0
execute if score @s rpg_bg_u matches 1.. run return 0
scoreboard players set @s rpg_bg_u 10
execute unless dimension minecraft:overworld run return run tellraw @s ["",{"text":"〖天使长〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  米迦勒之羽只能在主世界的高山之巅举起。","color":"#9C9A94","bold":false,"italic":false}]
execute unless biome ~ ~ ~ #rpg:bossgen/michael_highland run return run tellraw @s ["",{"text":"〖天使长〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  羽毛微微发凉——需在高山群系（Alpine / 冰川尖塔）举起。","color":"#9C9A94","bold":false,"italic":false}]
execute store result score #my rpg_bg run data get entity @s Pos[1]
execute unless score #my rpg_bg matches 250.. run return run tellraw @s ["",{"text":"〖天使长〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  还不够高——需要站在海拔 y ≥ 250 的高处。","color":"#9C9A94","bold":false,"italic":false}]
execute unless predicate rpg:bossgen/clear_weather run return run tellraw @s ["",{"text":"〖天使长〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  云层遮住了天光——需要晴天。","color":"#9C9A94","bold":false,"italic":false}]
execute unless score #daytime rpg_bg matches 0..12000 run return run tellraw @s ["",{"text":"〖天使长〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  天色已暗——需要在白天举起米迦勒之羽。","color":"#9C9A94","bold":false,"italic":false}]
function rpg:bossgen/michael/check_scent
scoreboard players set #req_via rpg_bg 5
scoreboard players set #req_lair rpg_bg 0
scoreboard players set #req_item rpg_bg 1
scoreboard players operation #req_fxn rpg_bg = #scent rpg_bg
function rpg:bossgen/b/michael/request
execute unless score #req_ok rpg_bg matches 1..2 run return 0
clear @s minecraft:paper[minecraft:custom_data~{rpg_pr_feather:1b}] 1
tag @s add rpg.bg.mic_feather
data modify storage rpg:bossgen fx set value {boss:"michael",via:"ritual",t:0,n:0}
execute store result storage rpg:bossgen fx.n int 1 run scoreboard players get #scent rpg_bg
function #rpg:bossgen_fx/item_use
