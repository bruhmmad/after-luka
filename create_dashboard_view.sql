create view dashboard_games as
select
    p.full_name,
    g.season_id,
    g.game_date,
    g.matchup,
    ROW_NUMBER() OVER (partition by player order by game_date) as career_game,
    extract(year from age(g.game_date, p.birth_date)) as player_age,
    g.minutes, g.pts, g.reb, g.ast, g.stl, g.blk, g.tov
from games g
join players p on g.player_id = p.player_id
;