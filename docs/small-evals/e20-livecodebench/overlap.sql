.mode csv
.import verdicts.csv results
.mode column
SELECT difficulty, count(*) AS n, sum(gemma4_12b) AS gemma,
       sum(gptoss20b) AS gpt, sum(ref9b) AS qwen,
       sum(qwen3coder30b) AS coder, sum(bolt) AS b1, sum(bolt_r2) AS b2,
       sum(bolt_r3) AS b3, sum(mellum2) AS mellum,
       sum(gemma4_12b*gptoss20b) AS shared_gpt,
       sum(gemma4_12b*ref9b) AS shared_qwen,
       sum(bolt*bolt_r2) AS shared_bolt
FROM results GROUP BY difficulty;
