select p.full_name, 
extract(year from age(g.game_date, p.birth_date)) as player_age,
count(*) as games,
round(AVG(g.pts), 1) as ppg
from games g
join players p on g.player_id = p.player_id
group by p.full_name, player_age
order by player_age
;
