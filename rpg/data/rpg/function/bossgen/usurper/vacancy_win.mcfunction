scoreboard players set #vacant rpg_bg 0
scoreboard players set #vacant_end rpg_bg 0
tellraw @a ["",{"text":"〖圣座〗","color":"#FFD85A","bold":true,"italic":false},{"text":"  篡夺者达里奥·所罗门已被击败，圣座空缺提前结束。","color":"#9C9A94","bold":false,"italic":false}]
data modify storage rpg:bossgen fx set value {boss:"usurper",via:"lair",t:0,n:0}
function #rpg:bossgen_fx/state
