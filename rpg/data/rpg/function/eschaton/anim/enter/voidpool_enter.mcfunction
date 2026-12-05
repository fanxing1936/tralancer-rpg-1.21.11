# 切到 voidpool_enter 并立即播放第一帧。
scoreboard players set @s rpg_lec_anim 17
scoreboard players set @s rpg_lec_t 0
return run function rpg:eschaton/anim/voidpool_enter/tick
