execute if entity @s[tag=rpg.bg.met.usurper] run return 0
tag @s add rpg.bg.met.usurper
scoreboard players add @s rpg_bg_met 1
scoreboard players add @s rpg_x_pt 15
scoreboard players add @s rpg_ex_xp 15
function rpg:explore/milestone
tellraw @s ["",{"text":"〖见闻录〗","color":"#D596F2","bold":true,"italic":false},{"text":"  首遇篡夺者 达里奥·所罗门　阅历 +15　探索点 +15","color":"#9C9A94","bold":false,"italic":false}]
