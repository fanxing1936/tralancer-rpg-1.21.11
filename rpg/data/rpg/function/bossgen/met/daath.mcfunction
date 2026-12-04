execute if entity @s[tag=rpg.bg.met.daath] run return 0
tag @s add rpg.bg.met.daath
scoreboard players add @s rpg_bg_met 1
scoreboard players add @s rpg_x_pt 15
scoreboard players add @s rpg_ex_xp 15
function rpg:explore/milestone
tellraw @s ["",{"text":"〖见闻录〗","color":"#62D9E8","bold":true,"italic":false},{"text":"  首遇达阿特 · 影子　阅历 +15　探索点 +15","color":"#9C9A94","bold":false,"italic":false}]
