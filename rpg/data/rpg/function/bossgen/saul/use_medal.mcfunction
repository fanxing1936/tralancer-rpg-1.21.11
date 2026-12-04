advancement revoke @s only rpg:bossgen/use_medal
execute if entity @s[tag=rpg.art.on] unless items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{k:9}}] run return 0
execute if score @s rpg_bg_u matches 1.. run return 0
scoreboard players set @s rpg_bg_u 10
execute unless dimension minecraft:overworld run return run tellraw @s ["",{"text":"〖扫罗〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  只能在主世界的战线或灰烬林使用十字军旧勋章。","color":"#9C9A94","bold":false,"italic":false}]
execute unless biome ~ ~ ~ #rpg:bossgen/saul_biomes run return run tellraw @s ["",{"text":"〖扫罗〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  旧勋章毫无反应——需在战线或灰烬林的平地使用。","color":"#9C9A94","bold":false,"italic":false}]
scoreboard players set #req_via rpg_bg 4
scoreboard players set #req_lair rpg_bg 0
scoreboard players set #req_item rpg_bg 1
function rpg:bossgen/b/saul/request
execute unless score #req_ok rpg_bg matches 1..2 run return 0
clear @s minecraft:iron_nugget[minecraft:custom_data~{rpg_bg_medal:1b}] 1
data modify storage rpg:bossgen fx set value {boss:"saul",via:"item",t:0,n:0}
function #rpg:bossgen_fx/item_use
