# 每 4 秒一响，最多七响；每响一圈金色波纹。脚下圣印随强度档变大
scoreboard players set #k rpg_bg_life 4
scoreboard players operation #m rpg_bg_life = #s rpg_bg_life
scoreboard players operation #m rpg_bg_life %= #k rpg_bg_life
execute if score #m rpg_bg_life matches 0 if score #s rpg_bg_life matches 4..28 run function rpg:bossgen_fx/pope/toll
execute if score #ph rpg_bg_life matches 1.. run function rpg:bossgen_fx/pope/seal
