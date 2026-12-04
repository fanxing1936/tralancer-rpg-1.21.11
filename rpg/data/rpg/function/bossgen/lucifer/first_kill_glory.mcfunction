execute if entity @s[tag=rpg.t.morningstar] run return 0
tag @s add rpg.t.morningstar
tellraw @a ["",{"text":"〖终战首杀〗","color":"#5FD68C","bold":true,"italic":false},{"text":"  ","color":"#9C9A94","bold":false,"italic":false},{"selector":"@s","color":"#E6DFCF","bold":true,"italic":false},{"text":"在火山口击退了最终的路西法！获得称号【晨星终结者】。","color":"#9C9A94","bold":false,"italic":false}]
