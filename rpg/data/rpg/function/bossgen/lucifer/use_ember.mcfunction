advancement revoke @s only rpg:bossgen/use_ember
execute if entity @s[tag=rpg.art.on] unless items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{k:9}}] run return 0
execute if score @s rpg_bg_u matches 1.. run return 0
scoreboard players set @s rpg_bg_u 10
execute unless dimension minecraft:overworld run return run tellraw @s ["",{"text":"〖撒旦出坑〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  七罪余烬只能在主世界的火山口（rpg:volcano）边缘献祭。","color":"#9C9A94","bold":false,"italic":false}]
# 检查是否在火山群系 64 格内（自身或 48 格四向任一为 rpg:volcano）
scoreboard players set #in_volc rpg_bg 0
execute if biome ~ ~ ~ rpg:volcano run scoreboard players set #in_volc rpg_bg 1
execute positioned ~48 ~ ~ if loaded ~ ~ ~ if biome ~ ~ ~ rpg:volcano run scoreboard players set #in_volc rpg_bg 1
execute positioned ~-48 ~ ~ if loaded ~ ~ ~ if biome ~ ~ ~ rpg:volcano run scoreboard players set #in_volc rpg_bg 1
execute positioned ~ ~ ~48 if loaded ~ ~ ~ if biome ~ ~ ~ rpg:volcano run scoreboard players set #in_volc rpg_bg 1
execute positioned ~ ~ ~-48 if loaded ~ ~ ~ if biome ~ ~ ~ rpg:volcano run scoreboard players set #in_volc rpg_bg 1
execute if score #in_volc rpg_bg matches 0 run return run tellraw @s ["",{"text":"〖撒旦出坑〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  余烬未能共鸣——需在火山群系（rpg:volcano）64 格内献祭。","color":"#9C9A94","bold":false,"italic":false}]
# 核对是否集齐全部 7 枚不同柱位的七罪余烬（不在此刻消耗；只在胜利时消耗）
scoreboard players set #em_have rpg_bg 0
execute store result score #ec rpg_bg run clear @s minecraft:blaze_powder[minecraft:custom_data~{rpg_bg_ember:1}] 0
execute if score #ec rpg_bg matches 1.. run scoreboard players add #em_have rpg_bg 1
execute store result score #ec rpg_bg run clear @s minecraft:blaze_powder[minecraft:custom_data~{rpg_bg_ember:2}] 0
execute if score #ec rpg_bg matches 1.. run scoreboard players add #em_have rpg_bg 1
execute store result score #ec rpg_bg run clear @s minecraft:blaze_powder[minecraft:custom_data~{rpg_bg_ember:3}] 0
execute if score #ec rpg_bg matches 1.. run scoreboard players add #em_have rpg_bg 1
execute store result score #ec rpg_bg run clear @s minecraft:blaze_powder[minecraft:custom_data~{rpg_bg_ember:4}] 0
execute if score #ec rpg_bg matches 1.. run scoreboard players add #em_have rpg_bg 1
execute store result score #ec rpg_bg run clear @s minecraft:blaze_powder[minecraft:custom_data~{rpg_bg_ember:5}] 0
execute if score #ec rpg_bg matches 1.. run scoreboard players add #em_have rpg_bg 1
execute store result score #ec rpg_bg run clear @s minecraft:blaze_powder[minecraft:custom_data~{rpg_bg_ember:6}] 0
execute if score #ec rpg_bg matches 1.. run scoreboard players add #em_have rpg_bg 1
execute store result score #ec rpg_bg run clear @s minecraft:blaze_powder[minecraft:custom_data~{rpg_bg_ember:7}] 0
execute if score #ec rpg_bg matches 1.. run scoreboard players add #em_have rpg_bg 1
execute unless score #em_have rpg_bg matches 7 run return run tellraw @s ["",{"text":"〖撒旦出坑〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  七罪余烬尚未齐备（需集齐全部七位领主各一枚）。","color":"#9C9A94","bold":false,"italic":false}]
scoreboard players set #req_via rpg_bg 5
scoreboard players set #req_lair rpg_bg 0
scoreboard players set #req_item rpg_bg 1
function rpg:bossgen/b/lucifer/request
execute unless score #req_ok rpg_bg matches 1..2 run return 0
tag @s add rpg.bg.luc_sacrifice
data modify storage rpg:bossgen fx set value {boss:"lucifer",via:"ritual",t:0,n:0}
function #rpg:bossgen_fx/item_use
