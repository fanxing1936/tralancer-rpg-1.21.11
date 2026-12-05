scoreboard players set @s rpg_lub_t 20
scoreboard players operation #lid rpg_lub = @s rpg_lub_id
execute as @e[tag=rpg.lub.l_rig] if score @s rpg_lub_id = #lid rpg_lub at @s run function rpg:leaper/anim/leap
execute as @e[tag=rpg.unit.f,distance=..16,limit=1,sort=nearest] run function rpg:lucifer_boss/p2/leaper/warn
execute store result score #lx rpg_lub run data get entity @s Pos[0] 100
execute store result score #lz rpg_lub run data get entity @s Pos[2] 100
execute store result score #tx rpg_lub run data get entity @e[tag=rpg.unit.f,distance=..16,limit=1,sort=nearest] Pos[0] 100
execute store result score #tz rpg_lub run data get entity @e[tag=rpg.unit.f,distance=..16,limit=1,sort=nearest] Pos[2] 100
scoreboard players operation #tx rpg_lub -= #lx rpg_lub
scoreboard players operation #tz rpg_lub -= #lz rpg_lub
execute store result entity @s Motion[0] double 0.0011 run scoreboard players get #tx rpg_lub
execute store result entity @s Motion[2] double 0.0011 run scoreboard players get #tz rpg_lub
data modify entity @s Motion[1] set value 0.85d
