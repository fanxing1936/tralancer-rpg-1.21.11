scoreboard players set @s rpg_lub_st 1
scoreboard players set @s rpg_lub_sk 36
scoreboard players set @s rpg_lub_t 0
function rpg:lucifer_boss/p3/truth/clear_clones
function rpg:lufinal/fx/blink/out
execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:satan_heart/anim/burrow
data merge entity @s {NoAI:1b,Invulnerable:1b}
execute unless score #vo_l15 rpg_lub matches 1 as @e[type=minecraft:player,gamemode=!spectator,gamemode=!creative,distance=..96] run function rpg:lufinal/say/u10
function rpg:lucifer_boss/vo/l15
