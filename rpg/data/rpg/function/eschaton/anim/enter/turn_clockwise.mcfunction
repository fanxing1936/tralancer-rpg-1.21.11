# 切到 turn_clockwise 并立即播放第一帧。
scoreboard players set @s rpg_lec_anim 16
scoreboard players set @s rpg_lec_t 0
return run function rpg:eschaton/anim/turn_clockwise/tick
