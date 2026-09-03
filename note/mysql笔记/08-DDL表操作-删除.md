# DDL 表操作 — 删除

> DDL 中删除表的两种方式：`DROP TABLE` 和 `TRUNCATE TABLE`，行为差异很大。

---

## 速查表

| 操作 | 语法 | 效果 |
|------|------|------|
| 删除表 | `DROP TABLE [IF EXISTS] 表名;` | 删除表结构和数据，**不可恢复** |
| 清空表数据 | `TRUNCATE TABLE 表名;` | 删除所有数据，**保留表结构**，重新创建 |

---

## 1. DROP TABLE — 删除整张表

```sql
-- 删除 student 表（不存在时不报错）
DROP TABLE IF EXISTS student;
```

执行后：
- 表结构**被删除**
- 表中所有数据**被删除**
- 该表**不复存在**，需要重新 `CREATE TABLE` 才能使用

---

## 2. TRUNCATE TABLE — 清空表数据

```sql
-- 清空 student 表的数据
TRUNCATE TABLE student;
```

执行后：
- 表中所有数据**被删除**
- 表结构**被保留**（字段、类型、索引等都在）
- 相当于创建了一个**全新的空表**

---

## DROP vs TRUNCATE 对比

| 特性 | DROP TABLE | TRUNCATE TABLE |
|------|-----------|----------------|
| 删除数据 | 是 | 是 |
| 删除表结构 | **是** | **否**（保留结构） |
| 需要重建表 | 是（重新 CREATE） | 否（直接可用） |
| 速度 | 快 | 更快（批量删除） |
| 可恢复性 | 不可恢复 | 不可恢复 |
| 自增计数器 | — | **重置**为初始值 |

---

## 什么时候用哪个？

- **想彻底删除表**：用 `DROP TABLE`
- **只想清空数据、保留表结构**：用 `TRUNCATE TABLE`
- **只想删除部分数据**：用 `DELETE FROM 表名 WHERE 条件`（DML 操作，不在 DDL 范围内）

---

## 注意事项

1. `TRUNCATE` 后自增主键会**重新从 1 开始**（`DELETE` 不会）
2. 如果表被其他表通过外键引用，`TRUNCATE` 可能会失败
3. 两种操作都**不可恢复**，生产环境务必做好备份
4. `DROP TABLE IF EXISTS` 是安全写法，推荐使用

---

## DDL 知识总结

```
DDL 操作
├── 数据库操作
│   ├── SHOW DATABASES              -- 查看所有数据库
│   ├── CREATE DATABASE             -- 创建数据库
│   ├── DROP DATABASE               -- 删除数据库
│   └── USE                         -- 切换数据库
└── 表操作
    ├── 查询
    │   ├── SHOW TABLES             -- 查看所有表
    │   ├── DESC 表名               -- 查看表结构
    │   └── SHOW CREATE TABLE       -- 查看建表语句
    ├── 创建
    │   └── CREATE TABLE (...)      -- 创建表
    ├── 修改
    │   ├── ADD                     -- 添加字段
    │   ├── MODIFY                  -- 修改数据类型
    │   ├── CHANGE                  -- 修改字段名和类型
    │   ├── DROP                    -- 删除字段
    │   └── RENAME TO               -- 修改表名
    └── 删除
        ├── DROP TABLE              -- 删除整张表
        └── TRUNCATE TABLE          -- 清空表数据
```

---

> 关联知识点：[DDL表操作-查询与创建](04-DDL表操作-查询与创建.md)、[DDL表操作-修改](06-DDL表操作-修改.md)

---

**上一张**：[DDL表操作-修改](06-DDL表操作-修改.md) | **下一张**：[约束Constraints](08-约束Constraints.md)
