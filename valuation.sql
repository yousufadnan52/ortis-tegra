CREATE VIEW positions AS SELECT *, round(units * px * fx, 2) AS mv FROM marks;
