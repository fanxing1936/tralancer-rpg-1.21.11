# 每刻（#bgm_n = 3/4 时）：一遍放完就重放
scoreboard players remove #bgm_t rpg_lufinal 1
execute if score #bgm_t rpg_lufinal matches ..0 if score #bgm_n rpg_lufinal matches 3 run function rpg:lufinal/music/play/3
execute if score #bgm_t rpg_lufinal matches ..0 if score #bgm_n rpg_lufinal matches 4 run function rpg:lufinal/music/play/4
