--busiest accounts--
WITH busy_accounts AS (SELECT owner_id,
                            SUM(requests) AS request_count,
                            RANK() OVER (ORDER BY SUM(requests) DESC) AS rnk
                      FROM api_tokens
                      GROUP BY owner_id
),
--scores served by the busiest accounts--
busiest_scopes AS (SELECT DISTINCT scope     
                    FROM api_tokens
                    WHERE owner_id IN (SELECT owner_id FROM busy_accounts WHERE rnk = 1)
                )
--scopes that are not in the busiest accounts--                
SELECT DISTINCT scope
FROM api_tokens
WHERE scope NOT IN (SELECT scope FROM busiest_scopes);
