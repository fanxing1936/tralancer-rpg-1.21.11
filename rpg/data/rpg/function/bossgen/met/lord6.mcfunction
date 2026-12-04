execute if entity @s[tag=rpg.bg.met.lord6] run return 0
tag @s add rpg.bg.met.lord6
scoreboard players add @s rpg_bg_met 1
scoreboard players add @s rpg_x_pt 15
scoreboard players add @s rpg_ex_xp 15
function rpg:explore/milestone
tellraw @s ["",{"text":"〖见闻录〗","color":"#D97AD9","bold":true,"italic":false},{"text":"  首遇七罪领主 · 贝利尔　阅历 +15　探索点 +15","color":"#9C9A94","bold":false,"italic":false}]
