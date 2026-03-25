INSERT INTO tasks (description, is_complete) VALUES
('Task 1', FALSE),
('Task 2', TRUE),
('Task 3', FALSE);

SELECT count_uncompleted_tasks() AS uncompleted_count;

CALL toggle_task_complete(1);

SELECT * FROM tasks;

SELECT count_uncompleted_tasks() AS uncompleted_count_after_toggle;

DELETE FROM tasks WHERE id = 3;

DELETE FROM tasks WHERE id = 2;

SELECT * FROM tasks;