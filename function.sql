DELIMITER //

CREATE FUNCTION count_uncompleted_tasks()
RETURNS INT
BEGIN
    DECLARE uncompleted_count INT;
    SELECT COUNT(*) INTO uncompleted_count FROM tasks WHERE is_complete = FALSE;
    RETURN uncompleted_count;
END //

DELIMITER ;