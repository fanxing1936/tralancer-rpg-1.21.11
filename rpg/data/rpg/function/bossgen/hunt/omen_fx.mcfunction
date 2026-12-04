data modify storage rpg:bossgen fx set value {boss:"hunt",via:"event",t:0,n:0}
execute store result storage rpg:bossgen fx.t int 1 run scoreboard players get #hunt_el rpg_bg
function #rpg:bossgen_fx/omen_tick
