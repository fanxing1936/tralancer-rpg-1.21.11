tag @s remove rpg.gd.goal_off
tag @s add rpg.gd.goal_on
tellraw @s ["",{"text":"〖旅途〗","color":"#C9A646","bold":true,"italic":false},{"text":"  屏幕目标：开。每三分钟在聊天栏提一次下一步。","color":"#9C9A94","bold":false,"italic":false}]
function rpg:guide/goal
