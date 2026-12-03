# 情境提示「weapon」（as 玩家）：第一次手持锻造过的武器时调用；每人只说一次，设置页能关
execute if entity @s[tag=rpg.gd.tips_off] run return 0
execute if entity @s[tag=rpg.gd.t.weapon] run return 0
tag @s add rpg.gd.t.weapon
tellraw @s ["",{"text":"〖提示〗","color":"#C9A646","bold":true,"italic":false},{"text":"  双击 F 进入格斗模式：1–5 选招、右键放出，Shift+F 退出。  ","color":"#9C9A94","bold":false,"italic":false},{"text":"了解更多 ›","color":"#8F7430","bold":false,"italic":false,"click_event":{"action":"open_url","url":"https://fanxing1936.github.io/tralancer-rpg-1.21.11/#t-weapon"},"hover_event":{"action":"show_text","value":{"text":"打开图鉴网页里的详细说明","color":"#9C9A94","bold":false,"italic":false}}}]
playsound minecraft:block.note_block.chime master @s ~ ~ ~ 0.5 1.4
