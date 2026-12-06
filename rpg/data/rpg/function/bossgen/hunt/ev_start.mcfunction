function rpg:events/place_near
scoreboard players set #ev rpg_ev 7
scoreboard players operation #end rpg_ev = #now rpg_ev
scoreboard players add #end rpg_ev 4200
data modify storage rpg:events cur.n set value "圣卫追猎"
execute store result storage rpg:events cur.x int 1 run data get entity @e[type=minecraft:marker,tag=rpg.ev.mk,limit=1] Pos[0]
execute store result storage rpg:events cur.z int 1 run data get entity @e[type=minecraft:marker,tag=rpg.ev.mk,limit=1] Pos[2]
scoreboard players operation #h_hunt rpg_bg = @s rpg_bg_id
scoreboard players set #hunt_st rpg_bg 1
scoreboard players set #hunt_el rpg_bg 0
scoreboard players set #hunt_tm rpg_bg 30
execute if score #omen_ov rpg_bg matches 1.. run scoreboard players operation #hunt_tm rpg_bg = #omen_ov rpg_bg
scoreboard players operation @s rpg_bg_cd_hunt = #now rpg_bg
scoreboard players add @s rpg_bg_cd_hunt 48000
scoreboard players set @s rpg_hud_hold 40
title @s actionbar ["",{"text":"教廷的人在找你","color":"#FFD85A","bold":true,"italic":false}]
tellraw @a[distance=..64] ["",{"text":"〖事件・圣卫追猎〗","color":"#FFD85A","bold":true,"italic":false},{"text":"  远处传来低沉的三声钟响——圣卫追猎队正在逼近。","color":"#9C9A94","bold":false,"italic":false}]
data modify storage rpg:bossgen fx set value {boss:"hunt",via:"event",t:0,n:0}
function #rpg:bossgen_fx/omen_start
