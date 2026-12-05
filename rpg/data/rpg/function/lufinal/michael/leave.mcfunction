scoreboard players set #on rpg_luf_life 1
# 收翼消散
summon minecraft:text_display ~ ~2 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:lufinal_fx",color:"#FFD85A"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[6.25f,6.25f,6.25f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 10
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 19
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
particle minecraft:end_rod ~ ~2 ~ 0.6 1.5 0.6 0.05 40 force @a[distance=..96]
playsound minecraft:block.beacon.deactivate hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 1.5 1.4
execute on passengers run kill @s
tp @s ~ -256 ~
kill @s
