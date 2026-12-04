function rpg:events/place_near
scoreboard players set #ev rpg_ev 8
scoreboard players operation #end rpg_ev = #now rpg_ev
scoreboard players add #end rpg_ev 2400
data modify storage rpg:events cur.n set value "火刑审判"
execute store result storage rpg:events cur.x int 1 run data get entity @e[type=minecraft:marker,tag=rpg.ev.mk,limit=1] Pos[0]
execute store result storage rpg:events cur.z int 1 run data get entity @e[type=minecraft:marker,tag=rpg.ev.mk,limit=1] Pos[2]
scoreboard players set #req_via rpg_bg 2
scoreboard players set #req_lair rpg_bg 0
scoreboard players set #req_item rpg_bg 0
function rpg:bossgen/b/jacques/request
