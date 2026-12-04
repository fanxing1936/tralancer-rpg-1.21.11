# 取消所有正在进行的预兆、清空队列并清扫 FX
scoreboard players set #st_saul rpg_bg 0
scoreboard players set #nat_saul rpg_bg 0
scoreboard players set #h_saul rpg_bg 0
scoreboard players set #q1_saul rpg_bg 0
scoreboard players set #q2_saul rpg_bg 0
scoreboard players set #q3_saul rpg_bg 0
scoreboard players set #qw_saul rpg_bg 0
scoreboard players set #st_jacques rpg_bg 0
scoreboard players set #nat_jacques rpg_bg 0
scoreboard players set #h_jacques rpg_bg 0
scoreboard players set #q1_jacques rpg_bg 0
scoreboard players set #q2_jacques rpg_bg 0
scoreboard players set #q3_jacques rpg_bg 0
scoreboard players set #qw_jacques rpg_bg 0
scoreboard players set #st_pope rpg_bg 0
scoreboard players set #nat_pope rpg_bg 0
scoreboard players set #h_pope rpg_bg 0
scoreboard players set #q1_pope rpg_bg 0
scoreboard players set #q2_pope rpg_bg 0
scoreboard players set #q3_pope rpg_bg 0
scoreboard players set #qw_pope rpg_bg 0
scoreboard players set #st_usurper rpg_bg 0
scoreboard players set #nat_usurper rpg_bg 0
scoreboard players set #h_usurper rpg_bg 0
scoreboard players set #q1_usurper rpg_bg 0
scoreboard players set #q2_usurper rpg_bg 0
scoreboard players set #q3_usurper rpg_bg 0
scoreboard players set #qw_usurper rpg_bg 0
scoreboard players set #st_michael rpg_bg 0
scoreboard players set #nat_michael rpg_bg 0
scoreboard players set #h_michael rpg_bg 0
scoreboard players set #q1_michael rpg_bg 0
scoreboard players set #q2_michael rpg_bg 0
scoreboard players set #q3_michael rpg_bg 0
scoreboard players set #qw_michael rpg_bg 0
scoreboard players set #st_lucifer rpg_bg 0
scoreboard players set #nat_lucifer rpg_bg 0
scoreboard players set #h_lucifer rpg_bg 0
scoreboard players set #q1_lucifer rpg_bg 0
scoreboard players set #q2_lucifer rpg_bg 0
scoreboard players set #q3_lucifer rpg_bg 0
scoreboard players set #qw_lucifer rpg_bg 0
scoreboard players set #th_lit1 rpg_bg 0
scoreboard players set #th_lit2 rpg_bg 0
scoreboard players set #th_lit3 rpg_bg 0
scoreboard players set #th_lit4 rpg_bg 0
scoreboard players set #th_lit5 rpg_bg 0
scoreboard players set #th_lit6 rpg_bg 0
scoreboard players set #th_lit7 rpg_bg 0
kill @e[type=minecraft:marker,tag=rpg.bg.drop]
kill @e[tag=rpg.bg.fx]
function rpg:bossgen/jacques/clear_escort
tellraw @s ["",{"text":"〖首领调度〗","color":"#C9A646","bold":true,"italic":false},{"text":"  已清空全部预兆、队列与视觉实体。","color":"#9C9A94","bold":false,"italic":false}]
