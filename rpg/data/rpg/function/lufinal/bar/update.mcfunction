# 三、四阶段：按血条数值换横幅分档（每 50 血一档）
execute unless score #bar rpg_lufinal matches 3..4 run return 0
execute store result score #v rpg_lufinal run bossbar get rpg:lucifer_boss value
execute store result score #m rpg_lufinal run bossbar get rpg:lucifer_boss max
scoreboard players operation #v rpg_lufinal *= #20 rpg_lufinal
execute if score #m rpg_lufinal matches 1.. run scoreboard players operation #v rpg_lufinal /= #m rpg_lufinal
execute if score #v rpg_lufinal = #barstep rpg_lufinal run return 0
scoreboard players operation #barstep rpg_lufinal = #v rpg_lufinal
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 0 run return run bossbar set rpg:lucifer_boss name {"text":"\ue240","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 1 run return run bossbar set rpg:lucifer_boss name {"text":"\ue241","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 2 run return run bossbar set rpg:lucifer_boss name {"text":"\ue242","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 3 run return run bossbar set rpg:lucifer_boss name {"text":"\ue243","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 4 run return run bossbar set rpg:lucifer_boss name {"text":"\ue244","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 5 run return run bossbar set rpg:lucifer_boss name {"text":"\ue245","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 6 run return run bossbar set rpg:lucifer_boss name {"text":"\ue246","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 7 run return run bossbar set rpg:lucifer_boss name {"text":"\ue247","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 8 run return run bossbar set rpg:lucifer_boss name {"text":"\ue248","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 9 run return run bossbar set rpg:lucifer_boss name {"text":"\ue249","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 10 run return run bossbar set rpg:lucifer_boss name {"text":"\ue24a","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 11 run return run bossbar set rpg:lucifer_boss name {"text":"\ue24b","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 12 run return run bossbar set rpg:lucifer_boss name {"text":"\ue24c","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 13 run return run bossbar set rpg:lucifer_boss name {"text":"\ue24d","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 14 run return run bossbar set rpg:lucifer_boss name {"text":"\ue24e","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 15 run return run bossbar set rpg:lucifer_boss name {"text":"\ue24f","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 16 run return run bossbar set rpg:lucifer_boss name {"text":"\ue250","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 17 run return run bossbar set rpg:lucifer_boss name {"text":"\ue251","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 18 run return run bossbar set rpg:lucifer_boss name {"text":"\ue252","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 19 run return run bossbar set rpg:lucifer_boss name {"text":"\ue253","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 3 if score #v rpg_lufinal matches 20 run return run bossbar set rpg:lucifer_boss name {"text":"\ue254","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 0 run return run bossbar set rpg:lucifer_boss name {"text":"\ue260","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 1 run return run bossbar set rpg:lucifer_boss name {"text":"\ue261","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 2 run return run bossbar set rpg:lucifer_boss name {"text":"\ue262","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 3 run return run bossbar set rpg:lucifer_boss name {"text":"\ue263","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 4 run return run bossbar set rpg:lucifer_boss name {"text":"\ue264","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 5 run return run bossbar set rpg:lucifer_boss name {"text":"\ue265","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 6 run return run bossbar set rpg:lucifer_boss name {"text":"\ue266","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 7 run return run bossbar set rpg:lucifer_boss name {"text":"\ue267","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 8 run return run bossbar set rpg:lucifer_boss name {"text":"\ue268","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 9 run return run bossbar set rpg:lucifer_boss name {"text":"\ue269","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 10 run return run bossbar set rpg:lucifer_boss name {"text":"\ue26a","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 11 run return run bossbar set rpg:lucifer_boss name {"text":"\ue26b","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 12 run return run bossbar set rpg:lucifer_boss name {"text":"\ue26c","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 13 run return run bossbar set rpg:lucifer_boss name {"text":"\ue26d","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 14 run return run bossbar set rpg:lucifer_boss name {"text":"\ue26e","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 15 run return run bossbar set rpg:lucifer_boss name {"text":"\ue26f","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 16 run return run bossbar set rpg:lucifer_boss name {"text":"\ue270","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 17 run return run bossbar set rpg:lucifer_boss name {"text":"\ue271","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 18 run return run bossbar set rpg:lucifer_boss name {"text":"\ue272","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 19 run return run bossbar set rpg:lucifer_boss name {"text":"\ue273","font":"rpg:lucifer_boss"}
execute if score #bar rpg_lufinal matches 4 if score #v rpg_lufinal matches 20 run return run bossbar set rpg:lucifer_boss name {"text":"\ue274","font":"rpg:lucifer_boss"}
