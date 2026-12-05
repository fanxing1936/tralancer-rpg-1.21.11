# 逻辑在每次换阶段（clear_stage*_subs）和总清场（clear）都会调。总清场时战场中心已经删掉：清掉终战的全部画面；
# 换阶段时只熄灯（七柱、虚影、生命树要留给下一段过场）
execute unless entity @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run return run function rpg:lufinal/clear_all
kill @e[tag=rpg.luf.pilfx]
kill @e[tag=rpg.luf.throne]
kill @e[tag=rpg.luf.corr]
kill @e[tag=rpg.luf.shadow]
kill @e[tag=rpg.luf.digest]
scoreboard players set #pull rpg_lufinal 0
scoreboard players set #enraged_fx rpg_lufinal 0
function rpg:lufinal/pillars/dim/1
function rpg:lufinal/pillars/dim/2
function rpg:lufinal/pillars/dim/3
function rpg:lufinal/pillars/dim/4
function rpg:lufinal/pillars/dim/5
function rpg:lufinal/pillars/dim/6
function rpg:lufinal/pillars/dim/7
