# DML 数据操作

> DML（Data Manipulation Language）用于对数据库表中的**数据记录**进行增、删、改操作。

---

## 速查表

| 操作 | 关键字 | 用途 |
|------|--------|------|
| 添加数据 | `INSERT INTO` | 向表中插入一条或多条记录 |
| 修改数据 | `UPDATE ... SET` | 修改表中满足条件的记录 |
| 删除数据 | `DELETE FROM` | 删除表中满足条件的记录 |

---

## 1. INSERT — 添加数据

### 1.1 为指定字段添加数据

```sql
INSERT INTO 表名 (字段1, 字段2) VALUES (值1, 值2);
```

**示例**：假设已有 `student` 表，结构如下：

| id | name | age | score |
|----|------|-----|-------|

```sql
-- 只插入姓名和年龄，score 字段使用默认值
INSERT INTO student (name, age) VALUES ('张三', 20);
```

执行结果：

| id | name | age | score |
|----|------|-----|-------|
| 1  | 张三 | 20  | NULL  |

### 1.2 为全部字段添加数据

```sql
INSERT INTO 表名 VALUES (值1, 值2, ...);
```

**示例**：按表中字段顺序提供所有值

```sql
INSERT INTO student VALUES (2, '李四', 22, 95.5);
```

执行结果：

| id | name | age | score |
|----|------|-----|-------|
| 1  | 张三 | 20  | NULL  |
| 2  | 李四 | 22  | 95.5  |

### 1.3 批量添加数据

两种 INSERT 语法均支持在 `VALUES` 后跟多组值，用逗号分隔：

```sql
-- 指定字段，批量插入
INSERT INTO student (name, age, score)
VALUES
    ('王五', 21, 88.0),
    ('赵六', 23, 92.5),
    ('孙七', 19, 76.0);
```

执行后一次性插入 3 条记录。

---

## 2. UPDATE — 修改数据

### 基本语法

```sql
UPDATE 表名
SET 字段1 = 值1, 字段2 = 值2, ...
[WHERE 条件];
```

### 2.1 修改单个字段

```sql
-- 将张三的年龄改为 21
UPDATE student SET age = 21 WHERE name = '张三';
```

### 2.2 修改多个字段

```sql
-- 将李四的年龄改为 24、成绩改为 98
UPDATE student SET age = 24, score = 98 WHERE name = '李四';
```

### 2.3 修改全部记录

```sql
-- 将所有学生的成绩加 5 分（注意：不加 WHERE 会修改全表！）
UPDATE student SET score = score + 5;
```

执行结果示例：

| id | name | age | score |
|----|------|-----|-------|
| 1  | 张三 | 21  | NULL  |
| 2  | 李四 | 24  | 103.0 |
| 3  | 王五 | 21  | 93.0  |
| 4  | 赵六 | 23  | 97.5  |
| 5  | 孙七 | 19  | 81.0  |

---

## 3. DELETE — 删除数据

### 基本语法

```sql
DELETE FROM 表名 [WHERE 条件];
```

### 3.1 删除指定记录

```sql
-- 删除 name 为 '孙七' 的记录
DELETE FROM student WHERE name = '孙七';
```

### 3.2 删除全部记录

```sql
-- 删除表中所有数据（谨慎！）
DELETE FROM student;
```

---

## 注意事项

1. **`WHERE` 子句至关重要**：`UPDATE` 和 `DELETE` 如果不加 `WHERE`，会作用于**全表所有记录**，这是生产环境中最常见的误操作之一
2. **`INSERT` 指定字段更安全**：使用 `INSERT INTO 表名 (字段...) VALUES` 的写法，即使表结构变化也不会出错；全字段写法依赖字段顺序，顺序变了就会数据错位
3. **批量插入的性能优势**：一次 `INSERT` 插入多条记录，比循环单条插入效率高得多
4. **`DELETE` vs `TRUNCATE`**：
   - `DELETE FROM 表名` 是 DML 操作，可加 `WHERE` 删除部分数据，自增计数器**不重置**
   - `TRUNCATE TABLE 表名` 是 DDL 操作，清空全部数据，自增计数器**重置**
5. **字符串值用单引号**：`VALUES` 中的字符串必须用单引号 `'` 包裹，数字不需要

---

## DDL 与 DML 对比

| 特性 | DDL（数据定义） | DML（数据操作） |
|------|----------------|----------------|
| 操作对象 | **表结构**（库、表、字段） | **表中的数据记录** |
| 关键字 | `CREATE`、`ALTER`、`DROP` | `INSERT`、`UPDATE`、`DELETE` |
| 是否影响数据 | 否 | 是 |
| 典型场景 | 建表、改字段、删表 | 插入记录、修改记录、删除记录 |
| 事务支持 | 不支持回滚 | 支持回滚（InnoDB） |

---

> 关联知识点：[SQL语句分类](02-SQL语句分类.md)、[DDL表操作-删除](07-DDL表操作-删除.md)

---

**上一张**：[约束Constraints](08-约束Constraints.md) | **下一张**：[DQL基本查询](10-DQL基本查询.md)
