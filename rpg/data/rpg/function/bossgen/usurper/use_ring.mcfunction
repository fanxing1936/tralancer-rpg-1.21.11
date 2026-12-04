advancement revoke @s only rpg:bossgen/use_ring
execute if entity @s[tag=rpg.art.on] unless items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{k:9}}] run return 0
execute if score @s rpg_bg_u matches 1.. run return 0
scoreboard players set @s rpg_bg_u 10
execute unless dimension minecraft:overworld run return run tellraw @s ["",{"text":"〖篡夺者〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  所罗门指环残片只能在主世界的圣城大教堂使用。","color":"#9C9A94","bold":false,"italic":false}]
function rpg:bossgen/cathedral/check_near
execute if score #near_cath rpg_bg matches 0 run return run tellraw @s ["",{"text":"〖篡夺者〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  需在圣城大教堂门前或殿内（36 格内）举起所罗门指环残片。","color":"#9C9A94","bold":false,"italic":false}]
execute at @e[type=minecraft:marker,tag=rpg.bg.cathedral,limit=1] run summon minecraft:marker ~ ~ ~ {Tags:["rpg.bg.drop","rpg.bg.drop.new"]}
scoreboard players set #req_via rpg_bg 4
scoreboard players set #req_lair rpg_bg 1
scoreboard players set #req_item rpg_bg 1
scoreboard players set #req_at_mark rpg_bg 1
function rpg:bossgen/b/usurper/request
execute unless score #req_ok rpg_bg matches 1..2 run return run kill @e[type=minecraft:marker,tag=rpg.bg.drop.new]
execute if score #near_cath rpg_bg matches 2 if score #req_ok rpg_bg matches 1 run tellraw @s ["",{"text":"〖篡夺者〗","color":"#D596F2","bold":true,"italic":false},{"text":"  圣座深处法阵亮起——请沿主殿长廊走入十字厅！","color":"#9C9A94","bold":false,"italic":false}]
clear @s minecraft:gold_nugget[minecraft:custom_data~{rpg_bg_ring:1b}] 1
data modify storage rpg:bossgen fx set value {boss:"usurper",via:"item",t:0,n:0}
function #rpg:bossgen_fx/item_use
