# #rpg:bossgen_fx/retreat 的入口（as 宿主 at 事件点）：按 storage rpg:bossgen fx.boss 分发
execute store result score #t rpg_bg_life run data get storage rpg:bossgen fx.t
execute store result score #len rpg_bg_life run data get storage rpg:bossgen fx.len
execute if score #len rpg_bg_life matches ..0 run scoreboard players set #len rpg_bg_life 600
execute store result score #n rpg_bg_life run data get storage rpg:bossgen fx.n
scoreboard players operation #ph rpg_bg_life = #t rpg_bg_life
scoreboard players set #4 rpg_bg_life 4
scoreboard players operation #ph rpg_bg_life *= #4 rpg_bg_life
scoreboard players operation #ph rpg_bg_life /= #len rpg_bg_life
scoreboard players operation #left rpg_bg_life = #len rpg_bg_life
scoreboard players operation #left rpg_bg_life -= #t rpg_bg_life
execute if score #left rpg_bg_life matches ..0 run scoreboard players set #left rpg_bg_life 20
scoreboard players set #20 rpg_bg_life 20
scoreboard players operation #s rpg_bg_life = #t rpg_bg_life
scoreboard players operation #s rpg_bg_life /= #20 rpg_bg_life
execute if data storage rpg:bossgen fx{boss:"saul"} run return run function rpg:bossgen_fx/saul/retreat
execute if data storage rpg:bossgen fx{boss:"jacques"} run return run function rpg:bossgen_fx/jacques/retreat
execute if data storage rpg:bossgen fx{boss:"pope"} run return run function rpg:bossgen_fx/pope/retreat
execute if data storage rpg:bossgen fx{boss:"usurper"} run return run function rpg:bossgen_fx/usurper/retreat
execute if data storage rpg:bossgen fx{boss:"michael"} run return run function rpg:bossgen_fx/michael/retreat
execute if data storage rpg:bossgen fx{boss:"lucifer"} run return run function rpg:bossgen_fx/lucifer/retreat
execute if data storage rpg:bossgen fx{boss:"hunt"} run return run function rpg:bossgen_fx/hunt/retreat
execute if data storage rpg:bossgen fx{boss:"lord1"} run return run function rpg:bossgen_fx/lord1/retreat
execute if data storage rpg:bossgen fx{boss:"lord2"} run return run function rpg:bossgen_fx/lord2/retreat
execute if data storage rpg:bossgen fx{boss:"lord3"} run return run function rpg:bossgen_fx/lord3/retreat
execute if data storage rpg:bossgen fx{boss:"lord4"} run return run function rpg:bossgen_fx/lord4/retreat
execute if data storage rpg:bossgen fx{boss:"lord5"} run return run function rpg:bossgen_fx/lord5/retreat
execute if data storage rpg:bossgen fx{boss:"lord6"} run return run function rpg:bossgen_fx/lord6/retreat
execute if data storage rpg:bossgen fx{boss:"lord7"} run return run function rpg:bossgen_fx/lord7/retreat
function rpg:bossgen_fx/generic/retreat
