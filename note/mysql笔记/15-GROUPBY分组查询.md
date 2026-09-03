# GROUP BY 分组查询

> `GROUP BY` 按指定字段将数据分组，常与聚合函数配合使用，实现分组统计。

---

## 基本语法

```sql
SELECT 字段, 聚合函数(字段)
FROM 表名
[WHERE 条件]
GROUP BY 分组字段
[HAVING 分组后过滤条件];
```

---

## 执行顺序

```
① FROM 表
② WHERE 条件
③ GROUP BY 分组字段
④ SELECT 字段、聚合函数
⑤ HAVING 过滤
⑥ ORDER BY
⑦ LIMIT
```

---

## 示例数据

使用 `employee` 表：

| id | name | age | dept | salary |
|----|------|-----|------|--------|
| 1 | 张三 | 25 | 技术部 | 8000 |
| 2 | 李四 | 30 | 市场部 | 7500 |
| 3 | 王五 | 28 | 技术部 | 9000 |
| 4 | 赵六 | 35 | 人事部 | 6500 |
| 5 | 孙七 | 22 | 市场部 | 7000 |

---

## 示例演示

### 示例 1：基础分组统计

```sql
-- 统计每个部门的人数
SELECT dept, COUNT(*) AS 人数
FROM employee
GROUP BY dept;
```

| dept | 人数 |
|------|------|
| 技术部 | 2 |
| 市场部 | 2 |
| 人事部 | 1 |

### 示例 2：分组 + 聚合函数

```sql
-- 统计每个部门的平均薪资
SELECT dept, AVG(salary) AS 平均薪资
FROM employee
GROUP BY dept;
```

| dept | 平均薪资 |
|------|---------|
| 技术部 | 8500.00 |
| 市场部 | 7250.00 |
| 人事部 | 6500.00 |

### 示例 3：WHERE + GROUP BY

```sql
-- 统计薪资大于7000的员工，按部门分组
SELECT dept, COUNT(*) AS 人数
FROM employee
WHERE salary > 7000
GROUP BY dept;
```

| dept | 人数 |
|------|------|
| 技术部 | 2 |
| 市场部 | 1 |

> WHERE 在分组前执行，先筛选出行，再分组

### 示例 4：HAVING 过滤分组结果

```sql
-- 查询平均薪资大于7500的部门
SELECT dept, AVG(salary) AS 平均薪资
FROM employee
GROUP BY dept
HAVING AVG(salary) > 7500;
```

| dept | 平均薪资 |
|------|---------|
| 技术部 | 8500.00 |

> HAVING 在分组后执行，对分组结果进行过滤

---

## WHERE vs HAVING 对比

| 特性 | WHERE | HAVING |
|------|-------|--------|
| 执行时机 | 分组**前**过滤 | 分组**后**过滤 |
| 能否使用聚合函数 | **不能** | **能** |
| 能否使用字段别名 | 不能 | 不能（但SELECT中可以） |
| 位置 | GROUP BY 之前 | GROUP BY 之后 |

### 示例对比

```sql
-- WHERE：筛选薪资>7000的员工，再按部门分组
SELECT dept, COUNT(*) AS cnt
FROM employee
WHERE salary > 7000
GROUP BY dept;

-- HAVING：先按部门分组，再筛选平均薪资>7500的部门
SELECT dept, AVG(salary) AS avg_sal
FROM employee
GROUP BY dept
HAVING avg_sal > 7500;
```

---

## 注意事项

1. `GROUP BY` 字段可以是多个：`GROUP BY dept, gender`（先按 dept 分组，再按 gender 细分）
2. `SELECT` 中非聚合字段**必须出现在** `GROUP BY` 中
3. `HAVING` 中可以使用字段别名（MySQL 特性），`WHERE` 中不行
4. 分组后默认按分组字段**升序**排列

---

## 常见错误

| 错误 | 原因 | 解决方案 |
|------|------|---------|
| SELECT 中有非聚合字段未出现在 GROUP BY | MySQL 非严格模式可能允许，但结果不确定 | 将非聚合字段加入 GROUP BY |
| WHERE 中使用聚合函数 | WHERE 在分组前执行，聚合值还未计算 | 改用 HAVING 或子查询 |

---

> 关联知识点：[聚合函数](13-聚合函数.md) | [DQL基本查询](10-DQL基本查询.md)

---

**上一张**：[聚合函数](14-聚合函数.md) | **下一张**：[DCL数据控制语言](16-DCL数据控制语言.md)
