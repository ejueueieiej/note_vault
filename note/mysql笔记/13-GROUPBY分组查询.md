# GROUP BY 分组查询

> `GROUP BY` 按某个字段将数据**分组**，再对每组数据进行聚合统计。比如"按部门统计人数"。

---

## 概念简述

聚合函数默认是对**整张表**的所有数据做统计。如果我们想"按部门分别统计"，就需要 `GROUP BY` 把数据分成若干组，然后对**每一组**分别执行聚合函数。

**通俗理解**：把一堆数据按某个特征分成若干"堆"，然后对每一"堆"做统计。

---

## 基本语法

```sql
SELECT 字段, 聚合函数(字段)
FROM 表名
[WHERE 条件]
GROUP BY 字段
[HAVING 分组后条件];
```

执行顺序：`FROM → WHERE → GROUP BY → 聚合计算 → HAVING → SELECT → ORDER BY`

---

## 示例数据

使用 `employee` 表：

| id | name  | age | dept   | salary |
|----|-------|-----|--------|--------|
| 1  | 张三  | 25  | 技术部 | 8000   |
| 2  | 李四  | 30  | 市场部 | 7500   |
| 3  | 王五  | 28  | 技术部 | 9000   |
| 4  | 赵六  | 35  | 人事部 | 6500   |
| 5  | 孙七  | 22  | 市场部 | 7000   |

---

## 由浅入深示例

### 示例 1：按部门统计人数

```sql
SELECT dept AS 部门, COUNT(*) AS 人数
FROM employee
GROUP BY dept;
```

| 部门   | 人数 |
|--------|------|
| 技术部 | 2    |
| 市场部 | 2    |
| 人事部 | 1    |

MySQL 先按 `dept` 把数据分成 3 组，再对每组执行 `COUNT(*)`。

### 示例 2：按部门统计薪资

```sql
SELECT
    dept AS 部门,
    COUNT(*) AS 人数,
    AVG(salary) AS 平均薪资,
    MAX(salary) AS 最高薪资
FROM employee
GROUP BY dept;
```

| 部门   | 人数 | 平均薪资 | 最高薪资 |
|--------|------|---------|---------|
| 技术部 | 2 | 8500.00 | 9000 |
| 市场部 | 2 | 7250.00 | 7500 |
| 人事部 | 1 | 6500.00 | 6500 |

### 示例 3：配合 WHERE 分组前过滤

```sql
-- 只看 25 岁以上的员工，按部门统计
SELECT dept AS 部门, COUNT(*) AS 人数
FROM employee
WHERE age > 25
GROUP BY dept;
```

| 部门   | 人数 |
|--------|------|
| 技术部 | 1    |
| 市场部 | 1    |
| 人事部 | 1    |

`WHERE age > 25` 先过滤掉张三（25）和孙七（22），再对剩余数据分组。

### 示例 4：配合 HAVING 分组后过滤

```sql
-- 只看人数超过 1 人的部门
SELECT dept AS 部门, COUNT(*) AS 人数
FROM employee
GROUP BY dept
HAVING COUNT(*) > 1;
```

| 部门   | 人数 |
|--------|------|
| 技术部 | 2    |
| 市场部 | 2    |

`HAVING` 在分组后过滤，去掉了只有 1 人的"人事部"。

---

## 注意事项

1. **`SELECT` 的字段有约束**：`GROUP BY` 之后，`SELECT` 中要么是 `GROUP BY` 的字段本身，要么是聚合函数。不能直接放其他字段（MySQL 5.7 之前允许但结果无意义）
2. **`WHERE` vs `HAVING` 的区别**：`WHERE` 在分组**前**过滤行，`HAVING` 在分组**后**过滤组。`HAVING` 可以用聚合函数，`WHERE` 不行
3. **可以按多个字段分组**：`GROUP BY dept, age` 表示按部门和年龄的组合分组
4. **分组后也可以排序**：`GROUP BY ... ORDER BY ...`，但通常不必要，因为 `GROUP BY` 结果已经按分组字段排序

---

> 关联知识点：[聚合函数](12-聚合函数.md)、[WHERE 与 HAVING 对比](14-WHERE与HAVING对比.md)

---

**上一张**：[聚合函数](12-聚合函数.md) | **下一张**：[WHERE 与 HAVING 对比](14-WHERE与HAVING对比.md)
