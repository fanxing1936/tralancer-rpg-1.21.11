# 切到 voidpool_exit 并立即播放第一帧。
scoreboard players set @s rpg_lec_anim 18
scoreboard players set @s rpg_lec_t 0
return run function rpg:eschaton/anim/voidpool_exit/tick
