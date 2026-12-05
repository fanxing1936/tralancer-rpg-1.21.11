# 碰撞体跟随前端树冠上的罪果显示实体（tag=rpg.luf.fruit, rpg_luf_lord=#ripe_lord）；无显示实体时悬停在树冠旁
execute as @e[tag=rpg.lub.fruit_hit,limit=1] run function rpg:lucifer_boss/p2/fruit/follow
execute as @e[tag=rpg.lub.fruit_hit,limit=1] run function rpg:lucifer_boss/p2/fruit/check_hit
execute unless score #ripe_lord rpg_lub matches 2..7 run return 0
scoreboard players remove #ripe_t rpg_lub 1
execute if score #ripe_t rpg_lub matches 40 run function rpg:lucifer_boss/p2/fruit/mark_drop
execute if score #ripe_t rpg_lub matches ..0 run function rpg:lucifer_boss/p2/fruit/land
