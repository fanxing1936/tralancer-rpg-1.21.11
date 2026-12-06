# 终战前端每刻。没有任何终战画面时一条命令就返回。由 add_lufinal_fx.py 生成。
execute if score #cut rpg_lufinal matches 1.. run function rpg:lufinal/cut/tick
function rpg:lufinal/sub/tick
execute if score #bgm_n rpg_lufinal matches 3..4 run function rpg:lufinal/music/tick
# 特效实体可能在区块卸载时躲过了清点（#on 被清成 0），区块再加载回来后要接着倒计时（2026-12-06：一根脊骨一直挂在天上）
execute unless score #on rpg_luf_life matches 1 unless entity @e[tag=rpg.luf.fx,limit=1] unless entity @e[tag=rpg.luf.pil,limit=1] run return 0
execute unless entity @e[tag=rpg.luf.fx,limit=1] unless entity @e[tag=rpg.luf.pil,limit=1] unless entity @e[tag=rpg.luf.fruit,limit=1] unless entity @e[tag=rpg.luf.mi,limit=1] unless score #bar rpg_lufinal matches 3..4 run return run scoreboard players set #on rpg_luf_life 0
execute as @e[tag=rpg.luf.fx] at @s run function rpg:lufinal/fx/tick
execute if entity @e[tag=rpg.luf.fruit,limit=1] at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run function rpg:lufinal/fruit/follow
execute if entity @e[tag=rpg.luf.shadow,limit=1] at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run tp @e[tag=rpg.luf.shadow] ~ -39.95 ~
execute as @e[type=minecraft:vindicator,tag=rpg.luf.mi] at @s run function rpg:lufinal/michael/tick
scoreboard players add #t rpg_lufinal 1
execute if score #pull rpg_lufinal matches 1 if predicate rpg:lufinal/every4 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function rpg:lufinal/fx/pull/tick
execute if score #enraged_fx rpg_lufinal matches 1 if predicate rpg:lufinal/every4 at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run particle minecraft:dust{color:[0.72,0.20,0.16],scale:2} ~ ~4 ~ 2 2 2 0 8 force @a[distance=..96]
execute if entity @e[tag=rpg.luf.digesting,limit=1] if predicate rpg:lufinal/every4 at @e[tag=rpg.luf.digesting,limit=1] run particle minecraft:dust{color:[0.72,0.20,0.16],scale:1.8} ~ ~2 ~ 1.5 1 1.5 0 10 force @a[distance=..96]
execute if score #bar rpg_lufinal matches 3..4 if predicate rpg:lufinal/every4 run function rpg:lufinal/bar/update
