# 切到 attack 并立即播放第一帧。
scoreboard players set @s rpg_lwh_anim 2
scoreboard players set @s rpg_lwh_t 0
return run function rpg:whisperer/anim/attack/tick
