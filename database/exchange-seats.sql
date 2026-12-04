-- Exchange Seats
-- Platform: LeetCode
-- Difficulty: Medium
-- Topics: Database

-- Although labeled as Python, this is an SQL query that uses window functions (`LEAD` and `LAG`) over rows ordered by `id` to swap adjacent students' seats. For odd `id`s, it fetches the next student's name using `LEAD` (falling back to the current student via `COALESCE` if it is the last row), while for even `id`s, it retrieves the previous student's name using `LAG`. The time complexity is $O(N \log N)$ due to sorting by `id` (or $O(N)$ if `id` is already sorted via an index), and the space complexity is $O(N)$ to store the window buffers and output rows.

SELECT
    id,
    CASE
        WHEN id % 2 = 1 THEN COALESCE(LEAD(student) OVER (ORDER BY id), student)
        ELSE LAG(student) OVER (ORDER BY id)
    END AS student
FROM Seat
ORDER BY id;