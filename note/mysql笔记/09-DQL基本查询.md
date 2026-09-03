# DQL 基本查询

> DQL（Data Query Language）是 SQL 中最常用的语句类型，用于从表中**查询数据**。

---

## 概念简述

DQL 的核心就是 `SELECT` 语句。所有的数据查询都通过它完成，从简单的全表查询到复杂的多条件筛选，都是 `SELECT` 的变体。

一条完整 DQL 语句的**执行顺序**（逻辑顺序，不是书写顺序）：

```
FROM   → 确定从哪张表取数据
WHERE  → 在分组前过滤行
GROUP BY → 分组
HAVING → 在分组后过滤组
SELECT → 选取要显示的字段
ORDER BY → 排序
LIMIT  → 限制返回行数
```

> 注意：书写顺序是 `SELECT → FROM → WHERE → GROUP BY → HAVING → ORDER BY → LIMIT`，但 MySQL 实际执行时是先 `FROM` 再 `WHERE` 再 `SELECT`。这也是为什么 `WHERE` 里不能用 `SELECT` 中的别名。

---

## 基本语法

### 查询全部数据

```sql
SELECT * FROM 表名;
```

### 查询指定字段

```sql
SELECT 字段1, 字段2 FROM 表名;
```

### 查询时指定别名

```sql
SELECT 字段1 AS 别名1, 字段2 AS 别名2 FROM 表名;
```

### 去重查询

```sql
SELECT DISTINCT 字段名 FROM 表名;
```

---

## 示例数据

以下示例均基于 `employee` 表：

| id | name  | age | dept   | salary |
|----|-------|-----|--------|--------|
| 1  | 张三  | 25  | 技术部 | 8000   |
| 2  | 李四  | 30  | 市场部 | 7500   |
| 3  | 王五  | 28  | 技术部 | 9000   |
| 4  | 赵六  | 35  | 人事部 | 6500   |
| 5  | 孙七  | 22  | 市场部 | 7000   |

---

## 由浅入深示例

### 示例 1：查询全部字段

```sql
SELECT * FROM employee;
```

| id | name  | age | dept   | salary |
|----|-------|-----|--------|--------|
| 1  | 张三  | 25  | 技术部 | 8000   |
| 2  | 李四  | 30  | 市场部 | 7500   |
| 3  | 王五  | 28  | 技术部 | 9000   |
| 4  | 赵六  | 35  | 人事部 | 6500   |
| 5  | 孙七  | 22  | 市场部 | 7000   |

> `*` 代表所有字段。实际开发中建议**指定字段名**，避免表结构变动导致查询异常。

### 示例 2：查询指定字段 + 别名

```sql
SELECT name AS 姓名, salary AS 月薪 FROM employee;
```

| 姓名 | 月薪 |
|------|------|
| 张三 | 8000 |
| 李四 | 7500 |
| 王五 | 9000 |
| 赵六 | 6500 |
| 孙七 | 7000 |

### 示例 3：去重查询

假设新增一条记录后，`dept` 字段有重复值：

```sql
SELECT DISTINCT dept FROM employee;
```

| dept |
|------|
| 技术部 |
| 市场部 |
| 人事部 |

`DISTINCT` 会去除重复行，只保留唯一值。

---

## 注意事项

1. **`SELECT *` 在开发中要慎用**：生产环境应明确列出所需字段，减少不必要的数据传输
2. **`AS` 别名可以省略 `AS` 关键字**：`SELECT name 姓名` 等价于 `SELECT name AS 姓名`，但加上 `AS` 更清晰
3. **`DISTINCT` 作用于所有选中字段**：如果 SELECT 了多个字段，`DISTINCT` 会把所有字段组合起来去重
4. **字符串值用单引号**：`WHERE name = '张三'`，数字不需要引号 `WHERE age = 25`

---

> 关联知识点：[SQL语句分类](02-SQL语句分类.md)、[DML数据操作](08-DML数据操作.md)

---

**上一张**：[DML数据操作](08-DML数据操作.md) | **下一张**：[ORDER BY 排序](10-ORDERBY排序.md)
