# 字幕计时（每刻）。英文长句按段在显示时间里依次换；说完了看队列里还有没有下一句
execute unless score #sub rpg_lufinal matches 1.. run return 0
scoreboard players remove #sub rpg_lufinal 1
execute if score #sub rpg_lufinal matches 0 if data storage rpg:lufinal q[0] run return run function rpg:lufinal/vo/next
execute if score #sub rpg_lufinal matches 0 run bossbar set rpg:lufinal_zh visible false
execute if score #sub rpg_lufinal matches 0 run bossbar set rpg:lufinal_en visible false
