-- Employees Whose Manager Left the Company
-- Platform: LeetCode
-- Difficulty: Easy
-- Topics: Database

-- This SQL query (written in your prompt, though formatted as SQL rather than Python) filters the `Employees` table to find low-earning workers (salary < 30,000) who are assigned a manager, and then uses a subquery with a `NOT IN` operator to exclude anyone whose manager still exists in the company. Finally, it sorts the resulting employee IDs in ascending order. The time complexity is $O(N^2)$ in the worst-case due to the nested subquery (or $O(N)$ with an optimized hash join by the database engine), and the space complexity is $O(N)$ to store the intermediate result and final output.

SELECT e1.employee_id
FROM Employees e1
WHERE e1.salary < 30000
  AND e1.manager_id IS NOT NULL
  AND e1.manager_id NOT IN (
      SELECT e2.employee_id 
      FROM Employees e2
  )
ORDER BY e1.employee_id;