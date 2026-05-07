CREATE TABLE dm.dm_f101_round_f_v2 (LIKE dm.dm_f101_round_f INCLUDING ALL); -- создание копии таблицы 



SELECT * FROM dm.dm_f101_round_f_v2;

delete FROM dm.dm_f101_round_f_v2;

SELECT * from logs.etl_log;