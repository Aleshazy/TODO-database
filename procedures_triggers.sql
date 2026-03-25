DELIMITER //

CREATE PROCEDURE toggle_task_complete(IN task_id INT)
BEGIN
    UPDATE tasks SET is_complete = NOT is_complete WHERE id = task_id;
END //

DELIMITER ;

DELIMITER //

CREATE TRIGGER before_delete_task
BEFORE DELETE ON tasks
FOR EACH ROW
BEGIN
    IF OLD.is_complete = FALSE THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Cannot delete uncompleted task';
    END IF;
END //

DELIMITER ;