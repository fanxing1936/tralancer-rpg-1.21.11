advancement revoke @s only rpg:bossgen/use_summons
execute if entity @s[tag=rpg.art.on] unless items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{k:9}}] run return 0
execute if score @s rpg_bg_u matches 1.. run return 0
scoreboard players set @s rpg_bg_u 10
execute unless dimension minecraft:overworld run return run tellraw @s ["",{"text":"〖教廷〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  审判传票只能在主世界的圣城大教堂门前使用。","color":"#9C9A94","bold":false,"italic":false}]
function rpg:bossgen/cathedral/check_near
execute if score #near_cath rpg_bg matches 0 run return run tellraw @s ["",{"text":"〖教廷〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  需在圣城大教堂门前或殿内（36 格内）出示审判传票。","color":"#9C9A94","bold":false,"italic":false}]
execute if score #vacant rpg_bg matches 1 run return run tellraw @s ["",{"text":"〖教廷〗","color":"#D596F2","bold":true,"italic":false},{"text":"  圣座此刻空缺，大教堂里坐着篡夺者，无人受理传票。","color":"#9C9A94","bold":false,"italic":false}]
execute at @e[type=minecraft:marker,tag=rpg.bg.cathedral,limit=1] run summon minecraft:marker ~ ~ ~ {Tags:["rpg.bg.drop","rpg.bg.drop.new"]}
scoreboard players set #req_via rpg_bg 4
scoreboard players set #req_lair rpg_bg 1
scoreboard players set #req_item rpg_bg 1
scoreboard players set #req_fxn rpg_bg 0
scoreboard players set #req_at_mark rpg_bg 1
function rpg:bossgen/b/pope/request
execute unless score #req_ok rpg_bg matches 1..2 run return run kill @e[type=minecraft:marker,tag=rpg.bg.drop.new]
execute if score #near_cath rpg_bg matches 2 if score #req_ok rpg_bg matches 1 run tellraw @s ["",{"text":"〖圣城大教堂〗","color":"#FFD85A","bold":true,"italic":false},{"text":"  圣殿深处钟声已响——请沿主殿长廊走入十字厅迎战！","color":"#9C9A94","bold":false,"italic":false}]
clear @s minecraft:paper[minecraft:custom_data~{rpg_bg_summons:1b}] 1
data modify storage rpg:bossgen fx set value {boss:"pope",via:"item",t:0,n:0}
function #rpg:bossgen_fx/item_use
