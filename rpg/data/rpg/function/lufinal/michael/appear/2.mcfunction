scoreboard players set #on rpg_luf_life 1
# 米迦勒虚影第 2 次（at 坑心）：从天上落下、出手、说一句话、收翼消散；生效那一刻调 #rpg:lufinal/michael_hit
kill @e[tag=rpg.luf.mi]
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] positioned ^ ^ ^-6 run summon minecraft:vindicator ~ ~6 ~ {Tags:["rpg.luf.mi","rpg.michael_spirit.carrier"],NoAI:1b,NoGravity:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,DeathLootTable:"minecraft:empty",active_effects:[{id:"minecraft:invisibility",duration:-1,amplifier:0b,show_particles:0b}]}
execute as @e[type=minecraft:vindicator,tag=rpg.luf.mi] at @s run tp @s ~ ~ ~ facing entity @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] feet
scoreboard players set #mi rpg_lufinal 0
scoreboard players set #min rpg_lufinal 2
execute at @e[type=minecraft:vindicator,tag=rpg.luf.mi,limit=1] run summon minecraft:text_display ~ ~ ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#FFD85A"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2f,0.01f,2f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 60
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 9
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
execute at @e[type=minecraft:vindicator,tag=rpg.luf.mi,limit=1] run particle minecraft:dust{color:[1.00,0.85,0.35],scale:1.6} ~ ~2 ~ 0.8 1.5 0.8 0 40 force @a[distance=..128]
execute at @e[type=minecraft:vindicator,tag=rpg.luf.mi,limit=1] run playsound minecraft:block.beacon.activate hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 2 1.4
function rpg:lufinal/vo/say {id:"L09"}
tellraw @a[distance=..160,gamemode=!spectator] ["",{"text":"〖天使长〗","color":"#FF805F","bold":true,"italic":false},{"text":" 𝔔𝔲𝔦𝔰 𝔲𝔱 𝔇𝔢𝔲𝔰","color":"#8F7430","bold":false,"italic":false},{"text":"  米迦勒斩断了藤蔓：树的花心露出来了。","color":"#9C9A94","bold":false,"italic":false}]
