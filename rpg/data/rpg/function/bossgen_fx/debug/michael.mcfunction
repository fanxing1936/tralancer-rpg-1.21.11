# 预览 michael 的画面（as 玩家）：不召唤 BOSS
data modify storage rpg:bossgen fx set value {boss:"michael",via:"item",t:0,len:200,n:0}
kill @e[type=minecraft:marker,tag=rpg.bg.dbg]
execute at @s run summon minecraft:marker ^ ^ ^8 {Tags:["rpg.bg.dbg"]}
scoreboard players set #dbg rpg_bg_life 0
tag @a remove rpg.bg.viewer
tag @s add rpg.bg.viewer
execute at @e[tag=rpg.bg.dbg,limit=1] run function #rpg:bossgen_fx/omen_start
schedule function rpg:bossgen_fx/debug/step 20t
