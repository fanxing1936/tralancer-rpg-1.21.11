data modify storage rpg:bossgen fx set value {boss:"lord3",via:"ritual",t:0,n:3}
function #rpg:bossgen_fx/spawn
function rpg:taint/lord3
tag @e[type=minecraft:vindicator,tag=rpg.advent,distance=..8,limit=1,sort=nearest] add rpg.bg.throne_lord
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.bg.throne_lord,distance=..8,limit=1,sort=nearest] rpg_bg_th 3
execute as @e[type=minecraft:vindicator,tag=rpg.bg.throne_lord,distance=..8,limit=1,sort=nearest] run function rpg:bossgen/throne/set_hp_macro with storage rpg:bossgen em
execute unless entity @e[type=minecraft:item_display,tag=rpg.totem,distance=..6] run function rpg:rite/place
tellraw @a[distance=..64] ["",{"text":"〖亚巴顿〗","color":"#A7AFC9","bold":true,"italic":false},{"text":"  祭坛余烬重燃，亚巴顿带着残余血量再度现身！","color":"#9C9A94","bold":false,"italic":false}]
