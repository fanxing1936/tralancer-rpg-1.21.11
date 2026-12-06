execute as @e[tag=rpg.luf.mic] run function rpg:lufinal/cut/kill_actor
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run particle minecraft:end_rod ~ ~30 ~ 3 5 3 0.05 80 force @a[tag=rpg.luf.cut]
execute as @e[tag=rpg.luf.phantom,type=minecraft:vindicator] run function rpg:prologue_lucifer/look/mortal
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run function rpg:lufinal/cut/fx/trinity
function rpg:lufinal/sub/l25
function rpg:lufinal/music/end
