# 切到 intro 并立即播放第一帧。
scoreboard players set @s rpg_lec_anim 11
scoreboard players set @s rpg_lec_t 0
return run function rpg:eschaton/anim/intro/tick
