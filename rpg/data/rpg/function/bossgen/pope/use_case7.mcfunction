advancement revoke @s only rpg:bossgen/use_case7
execute if entity @s[tag=rpg.art.on] unless items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{k:9}}] run return 0
execute if score @s rpg_bg_u matches 1.. run return 0
scoreboard players set @s rpg_bg_u 10
function rpg:bossgen/cathedral/check_near
execute if score #near_cath rpg_bg matches 0 run return run tellraw @s ["",{"text":"〖教廷〗","color":"#D4AF37","bold":true,"italic":false},{"text":"  请携带七柱结案记录前往圣城大教堂门前或殿内。","color":"#9C9A94","bold":false,"italic":false}]
execute if score #vacant rpg_bg matches 1 run return run tellraw @s ["",{"text":"〖教廷〗","color":"#D596F2","bold":true,"italic":false},{"text":"  圣座此刻空缺，教皇不在座上。","color":"#9C9A94","bold":false,"italic":false}]
execute at @e[type=minecraft:marker,tag=rpg.bg.cathedral,limit=1] run summon minecraft:marker ~ ~ ~ {Tags:["rpg.bg.drop","rpg.bg.drop.new"]}
scoreboard players set #req_via rpg_bg 3
scoreboard players set #req_lair rpg_bg 1
scoreboard players set #req_item rpg_bg 1
scoreboard players set #req_fxn rpg_bg 1
scoreboard players set #req_at_mark rpg_bg 1
function rpg:bossgen/b/pope/request
execute unless score #req_ok rpg_bg matches 1..2 run kill @e[type=minecraft:marker,tag=rpg.bg.drop.new]
execute if score #near_cath rpg_bg matches 2 if score #req_ok rpg_bg matches 1 run tellraw @s ["",{"text":"〖圣城大教堂〗","color":"#FFD85A","bold":true,"italic":false},{"text":"  圣殿深处钟声已响——请沿主殿长廊走入十字厅面见教皇！","color":"#9C9A94","bold":false,"italic":false}]
data modify storage rpg:bossgen fx set value {boss:"pope",via:"lair",t:0,n:1}
function #rpg:bossgen_fx/item_use
