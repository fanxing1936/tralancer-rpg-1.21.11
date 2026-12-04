# 首领调度每秒主循环（1 Hz）
schedule function rpg:bossgen/sec 20t
execute store result score #now rpg_bg run time query gametime
scoreboard players operation #day rpg_bg = #now rpg_bg
scoreboard players operation #day rpg_bg /= #24000 rpg_bg
execute store result score #daytime rpg_bg run time query daytime
execute as @a unless score @s rpg_bg_id matches 1.. run function rpg:bossgen/assign_id
# 兼容旧存档：主手持旧版无 consumable 的米迦勒之羽时自动补上长按组件
execute as @a if items entity @s weapon.mainhand minecraft:paper[minecraft:custom_data~{rpg_pr_feather:1b},!minecraft:consumable] run item modify entity @s weapon.mainhand rpg:bossgen/upgrade_feather
# 圣座空缺 7 游戏日到期检查
execute if score #vacant rpg_bg matches 1 if score #now rpg_bg >= #vacant_end rpg_bg run function rpg:bossgen/usurper/vacancy_expire
# 统计当前全服自然生成的人级/天级 BOSS 场数（上限 2）
function rpg:bossgen/count_active
# 推进全部 6 位 BOSS 的预兆 / 排队 / 活跃监控状态机
function rpg:bossgen/b/saul/tick_sec
function rpg:bossgen/b/jacques/tick_sec
function rpg:bossgen/b/pope/tick_sec
function rpg:bossgen/b/usurper/tick_sec
function rpg:bossgen/b/michael/tick_sec
function rpg:bossgen/b/lucifer/tick_sec
# 每 5 秒清扫一次孤儿部件
scoreboard players add #sweep_t rpg_bg 1
execute if score #sweep_t rpg_bg matches 5.. run function rpg:bossgen/sweep
# 步 1：扫罗自然触发（每 30 秒判定一次）
scoreboard players add #saul_scan rpg_bg 1
execute if score #saul_scan rpg_bg matches 30.. run function rpg:bossgen/saul/scan
# 步 3：雅克孤堡与圣殿前哨触发（夜间走近 24–28 格）+ 圣殿前哨延迟放置
function rpg:bossgen/jacques/lair_scan
# 步 4：大教堂进场触发（教皇七柱结案 / 圣座空缺篡夺者）+ 待落成大教堂重试
function rpg:bossgen/cathedral/scan
execute if score #cath_pending rpg_bg matches 1 if score #cath_built rpg_bg matches 0 if score #bq_st rpg_bg matches 0 if score #sweep_t rpg_bg matches 1 run function rpg:bossgen/cathedral/try_pending
# 步 6：七罪王座逐根点燃 / 余烬续打 / 延迟选址放置（同节奏尝试圣殿前哨）
function rpg:bossgen/throne/tick_sec
scoreboard players add #th_scan rpg_bg 1
execute if score #th_scan rpg_bg matches 10.. run function rpg:bossgen/throne/scan_place
execute if score #outpost_built rpg_bg matches 0 if score #th_scan rpg_bg matches 5 run function rpg:bossgen/jacques/outpost_scan_place
# 步 7：失乐园三位守关者见闻录首遇扫描
function rpg:bossgen/pl/met_scan
