# 切到 voidpull_loop 并立即播放第一帧。
scoreboard players set @s rpg_lec_anim 20
scoreboard players set @s rpg_lec_t 0
return run function rpg:eschaton/anim/voidpull_loop/tick
