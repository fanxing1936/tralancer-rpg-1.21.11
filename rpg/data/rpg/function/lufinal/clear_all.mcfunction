# 清掉终战的全部画面（失败、重置、调试）
kill @e[tag=rpg.luf.fx,tag=!rpg.luf.spine]
function rpg:lufinal/pillars/remove
function rpg:lufinal/fruit/clear
kill @e[tag=rpg.luf.apple]
kill @e[tag=rpg.luf.rot]
execute as @e[type=minecraft:vindicator,tag=rpg.luf.mi] run function rpg:lufinal/michael/leave
scoreboard players set #pull rpg_lufinal 0
scoreboard players set #enraged_fx rpg_lufinal 0
scoreboard players set #bar rpg_lufinal 0
function rpg:lufinal/sub/clear
function rpg:lufinal/music/stop
execute as @e[tag=rpg.luf.phantom] run function rpg:lufinal/cut/kill_actor
kill @e[tag=rpg.luf.tol]
