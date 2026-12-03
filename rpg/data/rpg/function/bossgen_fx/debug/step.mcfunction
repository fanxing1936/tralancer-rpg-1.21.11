scoreboard players add #dbg rpg_bg_life 1
execute store result storage rpg:bossgen fx.t int 20 run scoreboard players get #dbg rpg_bg_life
execute store result storage rpg:bossgen fx.n int 1 run scoreboard players get #dbg rpg_bg_life
execute if score #dbg rpg_bg_life matches ..9 as @a[tag=rpg.bg.viewer,limit=1] at @e[tag=rpg.bg.dbg,limit=1] run function #rpg:bossgen_fx/omen_tick
execute if score #dbg rpg_bg_life matches 1..7 as @a[tag=rpg.bg.viewer,limit=1] at @e[tag=rpg.bg.dbg,limit=1] positioned ~ ~ ~4 run function #rpg:bossgen_fx/altar_step
execute if score #dbg rpg_bg_life matches 10 as @a[tag=rpg.bg.viewer,limit=1] at @e[tag=rpg.bg.dbg,limit=1] run function #rpg:bossgen_fx/announce
execute if score #dbg rpg_bg_life matches 11 as @a[tag=rpg.bg.viewer,limit=1] at @e[tag=rpg.bg.dbg,limit=1] run function #rpg:bossgen_fx/spawn
execute if score #dbg rpg_bg_life matches 13 as @a[tag=rpg.bg.viewer,limit=1] at @e[tag=rpg.bg.dbg,limit=1] run function #rpg:bossgen_fx/retreat
execute if score #dbg rpg_bg_life matches ..12 run schedule function rpg:bossgen_fx/debug/step 20t
execute if score #dbg rpg_bg_life matches 13.. run kill @e[tag=rpg.bg.dbg]
execute if score #dbg rpg_bg_life matches 13.. run tag @a remove rpg.bg.viewer
