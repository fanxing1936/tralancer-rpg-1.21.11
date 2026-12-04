data modify storage rpg:bossgen fx set value {boss:"lucifer",via:"ritual",t:0,n:1}
execute store result storage rpg:bossgen fx.t int 1 run scoreboard players get #el_lucifer rpg_bg
function #rpg:bossgen_fx/altar_step
