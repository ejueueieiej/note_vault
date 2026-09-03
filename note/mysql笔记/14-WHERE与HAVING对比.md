# WHERE 与 HAVING 对比

> `WHERE` 和 `HAVING` 都用于**过滤数据**，但执行时机和能力完全不同，是面试和考试的高频考点。

---

## 问题引入

"WHERE 和 HAVING 都是过滤，为什么不能互相替代？"

因为它们在 SQL 执行顺序中处于**不同阶段**，`WHERE` 先执行、不能用聚合函数，`HAVING` 后执行、可以用聚合函数。

---

## 分别解释

### WHERE — 分组前过滤

- 在 `GROUP BY` **之前**执行
- 对**每一行**进行条件判断
- 不能使用聚合函数（`COUNT`、`SUM`、`AVG` 等）
- 用于筛选参与分组的原始数据

### HAVING — 分组后过滤

- 在 `GROUP BY` **之后**执行
- 对**每一个分组**进行条件判断
- **可以**使用聚合函数
- 用于筛选分组统计后的结果

---

## 对比表格

| 对比维度 | `WHERE` | `HAVING` |
|---------|---------|----------|
| 执行时机 | 分组**前** | 分组**后** |
| 过滤对象 | 原始的**行** | 聚合后的**组** |
| 能否用聚合函数 | **不能** | **能** |
| 位置 | `GROUP BY` 之前 | `GROUP BY` 之后 |
| 性能 | 更快（提前过滤） | 较晚执行 |

---

## 示例对比

使用 `employee` 表：

| id | name  | age | dept   | salary |
|----|-------|-----|--------|--------|
| 1  | 张三  | 25  | 技术部 | 8000   |
| 2  | 李四  | 30  | 市场部 | 7500   |
| 3  | 王五  | 28  | 技术部 | 9000   |
| 4  | 赵六  | 35  | 人事部 | 6500   |
| 5  | 孙七  | 22  | 市场部 | 7000   |

### 正确示例：WHERE 在前，HAVING 在后

```sql
-- 先用 WHERE 过滤掉 age <= 25 的行，再按部门分组，最后用 HAVING 过滤人数 > 1 的组
SELECT dept AS 部门, COUNT(*) AS 人数
FROM employee
WHERE age > 25
GROUP BY dept
HAVING COUNT(*) > 1;
```

执行过程拆解：

| 步骤 | 操作 | 结果 |
|------|------|------|
| 1 | `WHERE age > 25` | 剩余：李四(30)、王五(28)、赵六(35) |
| 2 | `GROUP BY dept` | 市场部{李四}、技术部{王五}、人事部{赵六} |
| 3 | `HAVING COUNT(*) > 1` | 每组都只有 1 人，全部被过滤，结果为空 |

### 错误示例：WHERE 中使用聚合函数

```sql
-- 错误！WHERE 中不能使用聚合函数
SELECT dept, COUNT(*) AS 人数
FROM employee
WHERE COUNT(*) > 1
GROUP BY dept;
```

MySQL 会报错：`Invalid use of group function`。

**正确写法**：把条件放到 `HAVING` 中：

```sql
SELECT dept, COUNT(*) AS 人数
FROM employee
GROUP BY dept
HAVING COUNT(*) > 1;
```

---

## 一句话总结

- **能用 `WHERE` 就用 `WHERE`**：提前过滤掉不需要的行，减少分组计算量，性能更好
- **必须用 `HAVING` 的场景**：过滤条件涉及聚合函数时（如"人数大于 1"），别无选择

---

## SQL 完整执行顺序回顾

```
FROM      确定数据来源
  ↓
WHERE     分组前过滤行（不能用聚合函数）
  ↓
GROUP BY  按字段分组
  ↓
SELECT    选取要展示的字段和聚合计算
  ↓
HAVING    分组后过滤组（可以用聚合函数）
  ↓
ORDER BY  排序
  ↓
LIMIT     限制行数
```

> 注意：虽然 `SELECT` 写在 `HAVING` 前面，但逻辑上 `SELECT` 中的聚合计算在 `HAVING` 之前完成，所以 `HAVING` 可以引用 `SELECT` 中的聚合结果（包括别名）。

---

> 关联知识点：[GROUP BY 分组查询](13-GROUPBY分组查询.md)、[聚合函数](12-聚合函数.md)、[DQL基本查询](09-DQL基本查询.md)

---

**上一张**：[GROUP BY 分组查询](13-GROUPBY分组查询.md) | **下一张**：无
