data modify storage rpg:bossgen fx set value {boss:"lord4",via:"event",t:0,n:4}
function #rpg:bossgen_fx/announce
data modify storage rpg:bossgen fx set value {boss:"lord4",via:"event",t:0,n:4}
function #rpg:bossgen_fx/spawn
execute positioned ~4 ~ ~ run function rpg:taint/lord4
execute as @a[distance=..64,gamemode=!spectator] run function rpg:bossgen/met/lord4
tellraw @a[distance=..64] ["",{"text":"〖事件・罪潮领主〗","color":"#B5D957","bold":true,"italic":false},{"text":"  潮退之际，别西卜循着罪气降临了！","color":"#9C9A94","bold":false,"italic":false}]
