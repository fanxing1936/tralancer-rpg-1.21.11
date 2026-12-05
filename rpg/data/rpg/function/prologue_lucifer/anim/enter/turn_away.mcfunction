# 切到 turn_away 并立即播放第一帧。
scoreboard players set @s rpg_prlu_anim 15
scoreboard players set @s rpg_prlu_t 0
return run function rpg:prologue_lucifer/anim/turn_away/tick
