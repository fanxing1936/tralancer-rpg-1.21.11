# 路西法终战前端：计分与存储初始化（load）
scoreboard objectives add rpg_lufinal dummy
scoreboard objectives add rpg_luf_lord dummy
scoreboard objectives add rpg_luf_pid dummy
scoreboard objectives add rpg_luf_life dummy
scoreboard objectives add rpg_luf_kd dummy
execute unless score #cut rpg_lufinal matches -2147483648.. run scoreboard players set #cut rpg_lufinal 0
scoreboard players set #20 rpg_lufinal 20
bossbar add rpg:lufinal_zh ""
bossbar set rpg:lufinal_zh color pink
bossbar set rpg:lufinal_zh style progress
bossbar set rpg:lufinal_zh value 0
bossbar add rpg:lufinal_en ""
bossbar set rpg:lufinal_en color pink
bossbar set rpg:lufinal_en value 0
