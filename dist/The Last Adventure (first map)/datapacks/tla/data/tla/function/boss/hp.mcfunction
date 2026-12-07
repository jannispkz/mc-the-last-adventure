$attribute @e[tag=hero,limit=1] max_health base set $(cap)
$data merge entity @e[tag=hero,limit=1] {Health:$(cap)f}
$bossbar set tla:hero max $(max)
