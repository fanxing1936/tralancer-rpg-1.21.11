# 切到 idle 并立即播放第一帧。
scoreboard players set @s rpg_lsh_anim 0
scoreboard players set @s rpg_lsh_t 0
return run function rpg:satan_heart/anim/idle/tick
