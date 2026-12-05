# 切到 endermitescatter_loop 并立即播放第一帧。
scoreboard players set @s rpg_lec_anim 9
scoreboard players set @s rpg_lec_t 0
return run function rpg:eschaton/anim/endermitescatter_loop/tick
