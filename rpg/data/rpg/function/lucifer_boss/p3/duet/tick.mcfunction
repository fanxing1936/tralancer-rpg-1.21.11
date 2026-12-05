# 0.8s 后释放第一柱罪约
execute if score @s rpg_lub_t matches 16 run function rpg:lucifer_boss/p3/duet/cast_a
# 第三次合奏：第二段将要叠上时唤出米迦勒虚影 3
execute if score @s rpg_lub_t matches 44 if score #duet_m3 rpg_lub matches 1 run function rpg:lucifer_boss/p3/duet/call_m3
# 3s（60 刻）后叠上第二柱罪约（若已被米迦勒 3 打断则跳过）
execute if score @s rpg_lub_t matches 76 if score #m3_cancel rpg_lub matches 0 run function rpg:lucifer_boss/p3/duet/cast_b
execute if score @s rpg_lub_t matches 76 if score #m3_cancel rpg_lub matches 1 run scoreboard players set #m3_cancel rpg_lub 0
# 合奏结束 → 进入 4 秒消化破绽（x2 伤害）
execute if score @s rpg_lub_t matches 90.. run function rpg:lucifer_boss/p3/digest/start
