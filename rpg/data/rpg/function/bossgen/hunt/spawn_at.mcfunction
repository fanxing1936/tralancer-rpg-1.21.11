data modify storage rpg:bossgen fx set value {boss:"hunt",via:"event",t:0,n:0}
function #rpg:bossgen_fx/spawn
execute positioned ~2 ~ ~ run function rpg:tower_guard/summon
execute positioned ~-2 ~ ~ run function rpg:royal_guard/summon
execute positioned ~ ~ ~2 run function rpg:end_illager/summon
tag @e[type=minecraft:vindicator,tag=rpg.hg,distance=..8] add rpg.bg.hunt
function rpg:royal_guard/summon
tag @e[type=minecraft:vindicator,tag=rpg.rg,tag=!rpg.bg.hunt,distance=..4,limit=1,sort=nearest] add rpg.bg.hunter
tag @e[type=minecraft:vindicator,tag=rpg.bg.hunter] add rpg.bg.hunt
attribute @e[type=minecraft:vindicator,tag=rpg.bg.hunter,limit=1] minecraft:max_health base set 480
data merge entity @e[type=minecraft:vindicator,tag=rpg.bg.hunter,limit=1] {Health:480f,CustomName:["",{"text":"追猎官","color":"#FFD85A","bold":true,"italic":false}],CustomNameVisible:1b}
bossbar set rpg:bossgen_hunter max 480
bossbar set rpg:bossgen_hunter value 480
bossbar set rpg:bossgen_hunter visible true
tellraw @a[distance=..64] ["",{"text":"〖圣卫追猎〗","color":"#FFD85A","bold":true,"italic":false},{"text":"  追猎官与三名圣卫落地了！击败追猎官或逃出 96 格即可脱身。","color":"#9C9A94","bold":false,"italic":false}]
