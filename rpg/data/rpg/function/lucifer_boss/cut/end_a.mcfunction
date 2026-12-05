# 过场 A 结束：若来自无底坑献祭则在 storage rpg:abyss center 生成一阶段，否则在当前位置生成。
execute if score #abyss_spawn rpg_lub matches 1 run function rpg:lucifer_boss/summon_at_abyss with storage rpg:abyss center
execute unless score #abyss_spawn rpg_lub matches 1 run function rpg:lucifer_boss/summon_stage1
scoreboard players set #abyss_spawn rpg_lub 0
# 若由首领调度（献祭）开启，补跑 bossgen 的 post_spawn（见闻录首遇与标记）
execute if score #nat_lucifer rpg_bg matches 1 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function rpg:bossgen/b/lucifer/post_spawn
