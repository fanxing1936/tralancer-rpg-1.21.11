tag @e[type=minecraft:marker,tag=rpg.bg.drop.new] add rpg.bg.drop.lucifer
tag @e[type=minecraft:marker,tag=rpg.bg.drop.new] remove rpg.bg.drop.new
scoreboard players set #st_lucifer rpg_bg 2
scoreboard players set #el_lucifer rpg_bg 0
scoreboard players set #tm_lucifer rpg_bg 60
execute if score #omen_ov rpg_bg matches 1.. run scoreboard players operation #tm_lucifer rpg_bg = #omen_ov rpg_bg
execute if score @s rpg_sef matches ..9 run tellraw @s ["",{"text":"〖撒旦出坑〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  它比你强很多（建议原质 10 阶）。离开落点 64 格可避开。","color":"#9C9A94","bold":false,"italic":false}]
data modify storage rpg:bossgen fx set value {boss:"lucifer",via:"advent",t:0,n:0}
execute if score #via_lucifer rpg_bg matches 2 run data modify storage rpg:bossgen fx.via set value "event"
execute if score #via_lucifer rpg_bg matches 3 run data modify storage rpg:bossgen fx.via set value "lair"
execute if score #via_lucifer rpg_bg matches 4 run data modify storage rpg:bossgen fx.via set value "item"
execute if score #via_lucifer rpg_bg matches 5 run data modify storage rpg:bossgen fx.via set value "ritual"
execute store result storage rpg:bossgen fx.n int 1 run scoreboard players get #fxn_lucifer rpg_bg
function #rpg:bossgen_fx/omen_start
