scoreboard players set #vacant rpg_bg 1
scoreboard players operation #vacant_end rpg_bg = #now rpg_bg
scoreboard players add #vacant_end rpg_bg 168000
tellraw @a ["",{"text":"〖圣座空缺〗","color":"#D596F2","bold":true,"italic":false},{"text":"  教皇陨落，圣城大教堂进入为期 7 个游戏日的圣座空缺。篡夺者正踞于座上。","color":"#9C9A94","bold":false,"italic":false}]
data modify storage rpg:bossgen fx set value {boss:"usurper",via:"lair",t:0,n:1}
function #rpg:bossgen_fx/state
