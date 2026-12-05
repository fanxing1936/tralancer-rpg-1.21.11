# 切到 turn_anticlockwise 并立即播放第一帧。
scoreboard players set @s rpg_lec_anim 15
scoreboard players set @s rpg_lec_t 0
return run function rpg:eschaton/anim/turn_anticlockwise/tick
