# 三、四阶段：按血条数值换横幅分档（每 50 血一档）
execute unless score #bar rpg_lufinal matches 3..4 run return 0
execute store result score #v rpg_lufinal run bossbar get rpg:lucifer_boss value
execute store result score #m rpg_lufinal run bossbar get rpg:lucifer_boss max
scoreboard players operation #v rpg_lufinal *= #20 rpg_lufinal
execute if score #m rpg_lufinal matches 1.. run scoreboard players operation #v rpg_lufinal /= #m rpg_lufinal
execute if score #v rpg_lufinal = #barstep rpg_lufinal run return 0
scoreboard players operation #barstep rpg_lufinal = #v rpg_lufinal
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 0 run return run bossbar set rpg:lucifer_boss name {"text":"\ue240\ue1f6\ue1f2\ue1fa","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 1 run return run bossbar set rpg:lucifer_boss name {"text":"\ue241\ue1f6\ue1f2\ue1fa","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 2 run return run bossbar set rpg:lucifer_boss name {"text":"\ue242\ue1f6\ue1f2\ue1fa","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 3 run return run bossbar set rpg:lucifer_boss name {"text":"\ue243\ue1f6\ue1f2\ue1fa","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 4 run return run bossbar set rpg:lucifer_boss name {"text":"\ue244\ue1f6\ue1f2\ue1fa","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 5 run return run bossbar set rpg:lucifer_boss name {"text":"\ue245\ue1f6\ue1f2\ue1fa","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 6 run return run bossbar set rpg:lucifer_boss name {"text":"\ue246\ue1f6\ue1f2\ue1fa","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 7 run return run bossbar set rpg:lucifer_boss name {"text":"\ue247\ue1f6\ue1f2\ue1fa","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 8 run return run bossbar set rpg:lucifer_boss name {"text":"\ue248\ue1f6\ue1f2\ue1fa","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 9 run return run bossbar set rpg:lucifer_boss name {"text":"\ue249\ue1f6\ue1f2\ue1fa","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 10 run return run bossbar set rpg:lucifer_boss name {"text":"\ue24a\ue1f6\ue1f2\ue1fa","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 11 run return run bossbar set rpg:lucifer_boss name {"text":"\ue24b\ue1f6\ue1f2\ue1fa","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 12 run return run bossbar set rpg:lucifer_boss name {"text":"\ue24c\ue1f6\ue1f2\ue1fa","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 13 run return run bossbar set rpg:lucifer_boss name {"text":"\ue24d\ue1f6\ue1f2\ue1fa","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 14 run return run bossbar set rpg:lucifer_boss name {"text":"\ue24e\ue1f6\ue1f2\ue1fa","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 15 run return run bossbar set rpg:lucifer_boss name {"text":"\ue24f\ue1f6\ue1f2\ue1fa","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 16 run return run bossbar set rpg:lucifer_boss name {"text":"\ue250\ue1f6\ue1f2\ue1fa","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 17 run return run bossbar set rpg:lucifer_boss name {"text":"\ue251\ue1f6\ue1f2\ue1fa","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 18 run return run bossbar set rpg:lucifer_boss name {"text":"\ue252\ue1f6\ue1f2\ue1fa","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 19 run return run bossbar set rpg:lucifer_boss name {"text":"\ue253\ue1f6\ue1f2\ue1fa","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 20 run return run bossbar set rpg:lucifer_boss name {"text":"\ue254\ue1f6\ue1f2\ue1fa","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 0 run return run bossbar set rpg:lucifer_boss name {"text":"\ue260\ue1f7\ue1f3\ue1fb","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 1 run return run bossbar set rpg:lucifer_boss name {"text":"\ue261\ue1f7\ue1f3\ue1fb","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 2 run return run bossbar set rpg:lucifer_boss name {"text":"\ue262\ue1f7\ue1f3\ue1fb","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 3 run return run bossbar set rpg:lucifer_boss name {"text":"\ue263\ue1f7\ue1f3\ue1fb","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 4 run return run bossbar set rpg:lucifer_boss name {"text":"\ue264\ue1f7\ue1f3\ue1fb","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 5 run return run bossbar set rpg:lucifer_boss name {"text":"\ue265\ue1f7\ue1f3\ue1fb","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 6 run return run bossbar set rpg:lucifer_boss name {"text":"\ue266\ue1f7\ue1f3\ue1fb","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 7 run return run bossbar set rpg:lucifer_boss name {"text":"\ue267\ue1f7\ue1f3\ue1fb","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 8 run return run bossbar set rpg:lucifer_boss name {"text":"\ue268\ue1f7\ue1f3\ue1fb","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 9 run return run bossbar set rpg:lucifer_boss name {"text":"\ue269\ue1f7\ue1f3\ue1fb","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 10 run return run bossbar set rpg:lucifer_boss name {"text":"\ue26a\ue1f7\ue1f3\ue1fb","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 11 run return run bossbar set rpg:lucifer_boss name {"text":"\ue26b\ue1f7\ue1f3\ue1fb","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 12 run return run bossbar set rpg:lucifer_boss name {"text":"\ue26c\ue1f7\ue1f3\ue1fb","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 13 run return run bossbar set rpg:lucifer_boss name {"text":"\ue26d\ue1f7\ue1f3\ue1fb","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 14 run return run bossbar set rpg:lucifer_boss name {"text":"\ue26e\ue1f7\ue1f3\ue1fb","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 15 run return run bossbar set rpg:lucifer_boss name {"text":"\ue26f\ue1f7\ue1f3\ue1fb","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 16 run return run bossbar set rpg:lucifer_boss name {"text":"\ue270\ue1f7\ue1f3\ue1fb","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 17 run return run bossbar set rpg:lucifer_boss name {"text":"\ue271\ue1f7\ue1f3\ue1fb","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 18 run return run bossbar set rpg:lucifer_boss name {"text":"\ue272\ue1f7\ue1f3\ue1fb","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 19 run return run bossbar set rpg:lucifer_boss name {"text":"\ue273\ue1f7\ue1f3\ue1fb","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 20 run return run bossbar set rpg:lucifer_boss name {"text":"\ue274\ue1f7\ue1f3\ue1fb","font":"rpg:lucifer_boss"}
