# 切到 walk 并立即播放第一帧。
scoreboard players set @s rpg_lec_anim 1
scoreboard players set @s rpg_lec_t 0
return run function rpg:eschaton/anim/walk/tick
