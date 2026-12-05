# 切到 charge 并立即播放第一帧。
scoreboard players set @s rpg_llp_anim 3
scoreboard players set @s rpg_llp_t 0
return run function rpg:leaper/anim/charge/tick
