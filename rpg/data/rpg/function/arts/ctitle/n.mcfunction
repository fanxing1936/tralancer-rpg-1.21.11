title @s times 0 14 6
title @s subtitle ["",{"text":"伤害 +","color":"#9C9A94","bold":false,"italic":false},{"score":{"name":"#cb","objective":"rpg_art"},"color":"#E6DFCF","bold":true,"italic":false},{"text":"%","color":"#E6DFCF","bold":true,"italic":false}]
execute if score @s rpg_art_cnt matches 2 run title @s title ["",{"score":{"name":"@s","objective":"rpg_art_cnt"},"color":"#FFF2A8","bold":true,"italic":false},{"text":" 连击","color":"#FFF2A8","bold":true,"italic":false}]
execute if score @s rpg_art_cnt matches 2 run playsound minecraft:entity.player.attack.strong player @s ~ ~ ~ 0.7 0.90
execute if score @s rpg_art_cnt matches 3 run title @s title ["",{"score":{"name":"@s","objective":"rpg_art_cnt"},"color":"#FFD85A","bold":true,"italic":false},{"text":" 连击","color":"#FFD85A","bold":true,"italic":false}]
execute if score @s rpg_art_cnt matches 3 run playsound minecraft:entity.player.attack.strong player @s ~ ~ ~ 0.7 1.05
execute if score @s rpg_art_cnt matches 4 run title @s title ["",{"score":{"name":"@s","objective":"rpg_art_cnt"},"color":"#FFA040","bold":true,"italic":false},{"text":" 连击","color":"#FFA040","bold":true,"italic":false}]
execute if score @s rpg_art_cnt matches 4 run playsound minecraft:entity.player.attack.strong player @s ~ ~ ~ 0.7 1.20
execute if score @s rpg_art_cnt matches 5.. run title @s title ["",{"score":{"name":"@s","objective":"rpg_art_cnt"},"color":"#FF5A3C","bold":true,"italic":false},{"text":" 连击","color":"#FF5A3C","bold":true,"italic":false}]
execute if score @s rpg_art_cnt matches 5.. run playsound minecraft:entity.player.attack.strong player @s ~ ~ ~ 0.7 1.35
