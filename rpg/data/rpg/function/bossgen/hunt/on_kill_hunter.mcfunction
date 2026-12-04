advancement revoke @s only rpg:bossgen/kill_hunter
scoreboard players set #hunt_won rpg_bg 1
loot give @s loot rpg:bossgen/item/summons
loot give @s loot rpg:elite/badge
loot give @s loot rpg:elite/badge
function rpg:bossgen/heresy/sub_3
tellraw @s ["",{"text":"〖圣卫追猎〗","color":"#FFD85A","bold":true,"italic":false},{"text":"  追猎官倒下了！你拾起了一张审判传票、精英徽记 ×2（异端值 −3）。","color":"#9C9A94","bold":false,"italic":false}]
function rpg:events/end
