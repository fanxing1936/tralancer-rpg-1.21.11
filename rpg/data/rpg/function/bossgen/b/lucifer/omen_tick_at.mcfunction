data modify storage rpg:bossgen fx set value {boss:"lucifer",via:"advent",t:0,n:0}
execute if score #via_lucifer rpg_bg matches 2 run data modify storage rpg:bossgen fx.via set value "event"
execute if score #via_lucifer rpg_bg matches 3 run data modify storage rpg:bossgen fx.via set value "lair"
execute if score #via_lucifer rpg_bg matches 4 run data modify storage rpg:bossgen fx.via set value "item"
execute if score #via_lucifer rpg_bg matches 5 run data modify storage rpg:bossgen fx.via set value "ritual"
execute store result storage rpg:bossgen fx.t int 1 run scoreboard players get #el_lucifer rpg_bg
execute store result storage rpg:bossgen fx.n int 1 run scoreboard players get #fxn_lucifer rpg_bg
function #rpg:bossgen_fx/omen_tick
execute if score #el_lucifer rpg_bg matches 140 run function rpg:bossgen/lucifer/pillar_1
execute if score #el_lucifer rpg_bg matches 280 run function rpg:bossgen/lucifer/pillar_2
execute if score #el_lucifer rpg_bg matches 420 run function rpg:bossgen/lucifer/pillar_3
execute if score #el_lucifer rpg_bg matches 560 run function rpg:bossgen/lucifer/pillar_4
execute if score #el_lucifer rpg_bg matches 700 run function rpg:bossgen/lucifer/pillar_5
execute if score #el_lucifer rpg_bg matches 840 run function rpg:bossgen/lucifer/pillar_6
execute if score #el_lucifer rpg_bg matches 980 run function rpg:bossgen/lucifer/pillar_7
