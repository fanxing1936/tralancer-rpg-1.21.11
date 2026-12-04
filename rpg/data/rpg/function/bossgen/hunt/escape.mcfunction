execute at @e[type=minecraft:vindicator,tag=rpg.bg.hunter,limit=1] run function rpg:bossgen/hunt/retreat_fx
execute as @a if score @s rpg_bg_id = #h_hunt rpg_bg run tellraw @s ["",{"text":"〖圣卫追猎〗","color":"#FFD85A","bold":true,"italic":false},{"text":"  追猎队撤走了，但教廷仍未忘记你的名字（异端值不变）。","color":"#9C9A94","bold":false,"italic":false}]
function rpg:events/end
