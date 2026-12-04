data modify storage rpg:bossgen fx set value {boss:"usurper",via:"advent",t:0,n:0}
execute if score #via_usurper rpg_bg matches 2 run data modify storage rpg:bossgen fx.via set value "event"
execute if score #via_usurper rpg_bg matches 3 run data modify storage rpg:bossgen fx.via set value "lair"
execute if score #via_usurper rpg_bg matches 4 run data modify storage rpg:bossgen fx.via set value "item"
execute if score #via_usurper rpg_bg matches 5 run data modify storage rpg:bossgen fx.via set value "ritual"
execute store result storage rpg:bossgen fx.t int 1 run scoreboard players get #el_usurper rpg_bg
execute store result storage rpg:bossgen fx.n int 1 run scoreboard players get #fxn_usurper rpg_bg
function #rpg:bossgen_fx/omen_tick
