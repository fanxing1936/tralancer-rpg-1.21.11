data modify storage rpg:bossgen fx set value {boss:"lord2",via:"ritual",t:0,n:2}
function #rpg:bossgen_fx/announce
data modify storage rpg:bossgen fx set value {boss:"lord2",via:"ritual",t:0,n:2}
function #rpg:bossgen_fx/spawn
function rpg:taint/lord2
tag @e[type=minecraft:vindicator,tag=rpg.advent,distance=..8,limit=1,sort=nearest] add rpg.bg.throne_lord
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.bg.throne_lord,distance=..8,limit=1,sort=nearest] rpg_bg_th 2
# 自动在祭坛中央布好驱魔法阵图腾
execute unless entity @e[type=minecraft:item_display,tag=rpg.totem,distance=..6] run function rpg:rite/place
execute as @a[distance=..64,gamemode=!spectator] run function rpg:bossgen/met/lord2
tellraw @a[distance=..64] ["",{"text":"〖利维坦〗","color":"#4F9EF0","bold":true,"italic":false},{"text":"  利维坦已降临于罪之王座！驱魔法阵已就位。","color":"#9C9A94","bold":false,"italic":false}]
