scoreboard players add @s rpg_bk_lord5 1
execute unless score @s rpg_bk_lord5 matches 1 run return 0
scoreboard players add @s rpg_ex_xp 40
tellraw @s ["",{"text":"〖原质〗","color":"#D4AF37","bold":true,"italic":false},{"text":"  首次驱魔萨麦尔 · 阅历 +40","color":"#9C9A94","bold":false,"italic":false}]
