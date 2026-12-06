# 营地正中（as/at 它）：变成营地锚点，跑 #rpg:camp_built（临时 -2 号，只放这一处）
tag @s remove rpg.st.camp
tag @s add rpg.tw.a
tag @s add rpg.tw.at.camp
scoreboard players set @s rpg_tw_id -2
scoreboard players set #built rpg_tw -2
function #rpg:camp_built
scoreboard players set @e[distance=..12,scores={rpg_tw_id=-2}] rpg_tw_id 0
