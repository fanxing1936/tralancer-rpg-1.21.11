# 切到 walk 并立即播放第一帧。
scoreboard players set @s rpg_lwh_anim 1
scoreboard players set @s rpg_lwh_t 0
return run function rpg:whisperer/anim/walk/tick
