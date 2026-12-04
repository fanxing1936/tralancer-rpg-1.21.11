data modify storage rpg:bossgen fx set value {boss:"lucifer",via:"advent",t:0,n:0}
execute if score #via_lucifer rpg_bg matches 2 run data modify storage rpg:bossgen fx.via set value "event"
execute if score #via_lucifer rpg_bg matches 3 run data modify storage rpg:bossgen fx.via set value "lair"
execute if score #via_lucifer rpg_bg matches 4 run data modify storage rpg:bossgen fx.via set value "item"
execute if score #via_lucifer rpg_bg matches 5 run data modify storage rpg:bossgen fx.via set value "ritual"
execute store result storage rpg:bossgen fx.t int 1 run scoreboard players get #el_lucifer rpg_bg
function #rpg:bossgen_fx/omen_cancel
