# 撒旦动画（as 载体）。rpg_lsh_anim = 当前片段，rpg_lsh_t = 已播放刻数。
execute unless score @s rpg_lsh_anim matches 0.. run function rpg:satan_heart/anim/init
# 每 4 刻量一次水平位移：走过 8/100 格以上记为在走，没走就回 idle
scoreboard players add @s rpg_lsh_mc 1
execute if score @s rpg_lsh_mc matches 4.. run function rpg:satan_heart/anim/stride
execute if score @s rpg_lsh_anim matches 0 if score @s rpg_lsh_mv matches 1.. run return run function rpg:satan_heart/anim/enter/walk
execute if score @s rpg_lsh_anim matches 1 if score @s rpg_lsh_mv matches 0 run return run function rpg:satan_heart/anim/enter/idle
execute if score @s rpg_lsh_anim matches 0 run return run function rpg:satan_heart/anim/idle/tick
execute if score @s rpg_lsh_anim matches 1 run return run function rpg:satan_heart/anim/walk/tick
execute if score @s rpg_lsh_anim matches 2 run return run function rpg:satan_heart/anim/pounce/tick
execute if score @s rpg_lsh_anim matches 3 run return run function rpg:satan_heart/anim/burrow/tick
execute if score @s rpg_lsh_anim matches 4 run return run function rpg:satan_heart/anim/emerge/tick
execute if score @s rpg_lsh_anim matches 5 run return run function rpg:satan_heart/anim/stagger/tick
