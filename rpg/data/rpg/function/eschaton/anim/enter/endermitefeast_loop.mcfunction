# 切到 endermitefeast_loop 并立即播放第一帧。
scoreboard players set @s rpg_lec_anim 6
scoreboard players set @s rpg_lec_t 0
return run function rpg:eschaton/anim/endermitefeast_loop/tick
