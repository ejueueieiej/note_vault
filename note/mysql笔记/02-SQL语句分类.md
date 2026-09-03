# SQL 语句分类

> SQL（Structured Query Language）是操作关系型数据库的标准语言，按功能分为四大类。

---

## 四大分类速查表

| 分类 | 全称 | 作用 | 常见关键字 |
|------|------|------|-----------|
| **DDL** | Data Definition Language | 数据定义语言，定义数据库对象 | `CREATE`、`ALTER`、`DROP`、`TRUNCATE` |
| **DML** | Data Manipulation Language | 数据操作语言，进行增删改 | `INSERT`、`UPDATE`、`DELETE` |
| **DQL** | Data Query Language | 数据查询语言，进行查询 | `SELECT` |
| **DCL** | Data Control Language | 数据控制语言，管理用户和权限 | `CREATE USER`、`GRANT`、`REVOKE` |

---

## 分类详解

### DDL — 数据定义语言

用于定义和管理数据库对象（数据库、表、列等）。

```sql
-- 创建数据库
CREATE DATABASE mydb;

-- 创建表
CREATE TABLE student (
    id INT,
    name VARCHAR(20)
);
```

### DML — 数据操作语言

用于对表中的数据进行增、删、改操作。

```sql
-- 插入数据
INSERT INTO student VALUES (1, '张三');

-- 修改数据
UPDATE student SET name = '李四' WHERE id = 1;

-- 删除数据
DELETE FROM student WHERE id = 1;
```

### DQL — 数据查询语言

用于查询表中的数据，是最常用的操作。

```sql
-- 查询所有数据
SELECT * FROM student;

-- 条件查询
SELECT * FROM student WHERE id = 1;
```

### DCL — 数据控制语言

用于管理数据库用户的访问权限。

```sql
-- 创建用户
CREATE USER 'newuser'@'localhost' IDENTIFIED BY 'password';

-- 授权
GRANT ALL ON mydb.* TO 'newuser'@'localhost';
```

---

## 小结

- **DDL** 管结构（建表、改表）
- **DML** 管数据（增删改）
- **DQL** 管查询（查）
- **DCL** 管权限（用户、授权）


---

**上一张**：[MySQL基础与启动](01-MySQL基础与启动.md) | **下一张**：[DDL数据库操作](03-DDL数据库操作.md)
