# 切到 leap 并立即播放第一帧。
scoreboard players set @s rpg_llp_anim 5
scoreboard players set @s rpg_llp_t 0
return run function rpg:leaper/anim/leap/tick
