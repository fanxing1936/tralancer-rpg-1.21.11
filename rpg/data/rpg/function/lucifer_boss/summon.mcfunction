# 在执行位置开战（调试/手动入口）。同一时间只允许一场。
execute if score #fight rpg_lub matches 1 run return run tellraw @s ["",{"text":"〖路西法〗","color":"#34975A","bold":true,"italic":false},{"text":"  ","color":"#9C9A94","bold":false,"italic":false},{"text":"已经有一场路西法战；先用 /function rpg:lucifer_boss/clear 清场。","color":"#9C9A94","bold":false,"italic":false}]
scoreboard players set #abyss_spawn rpg_lub 0
function rpg:lucifer_boss/summon_stage1
