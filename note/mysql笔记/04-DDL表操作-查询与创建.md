# DDL 表操作 — 查询与创建

> 对数据库中的表进行查询和创建操作，是 DDL 中最核心的内容。

---

## 前置条件

在进行表操作之前，必须先**进入一个数据库**：

```sql
USE 数据库名;
```

---

## 速查表

| 操作 | 语法 |
|------|------|
| 查询当前数据库所有表 | `SHOW TABLES;` |
| 查询表结构 | `DESC 表名;` |
| 查询建表语句 | `SHOW CREATE TABLE 表名;` |
| 创建表 | `CREATE TABLE 表名 (...);` |

---

## 1. 查询表

```sql
-- 查看当前数据库中所有表
SHOW TABLES;

-- 查看某张表的字段信息（结构）
DESC student;

-- 查看某张表的完整建表语句
SHOW CREATE TABLE student;
```

`DESC` 的输出包含：`Field`（字段名）、`Type`（类型）、`Null`（是否可为空）、`Key`（索引类型）、`Default`（默认值）等。

---

## 2. 创建表

### 标准语法

```sql
CREATE TABLE 表名 (
    字段1  字段1类型  [COMMENT '字段1注释'],
    字段2  字段2类型  [COMMENT '字段2注释'],
    ...
    字段n  字段n类型  [COMMENT '字段n注释']
) [COMMENT '表注释'];
```

### 实战示例

```sql
CREATE TABLE student (
    id      INT          COMMENT '学号',
    name    VARCHAR(20)  COMMENT '姓名',
    age     INT          COMMENT '年龄',
    gender  CHAR(1)      COMMENT '性别'
) COMMENT '学生表';
```

### 说明

- `COMMENT` 是可选的注释，方便后续维护
- 字段之间用**逗号**分隔，**最后一个字段后面不加逗号**
- 括号后面可以加 `COMMENT '表注释'`
- 字段类型详见 [MySQL数据类型](05-MySQL数据类型.md)

---

## 注意事项

1. `DESC` 和 `SHOW CREATE TABLE` 都可以在不查数据的情况下了解表结构
2. `SHOW CREATE TABLE` 的输出可以直接复制出来再执行，适合做表结构迁移
3. 创建表时字段名不能重复

---

## 执行顺序

```
1. USE mydb;                    -- 先进入数据库
2. SHOW TABLES;                 -- 查看有哪些表
3. CREATE TABLE student (...);  -- 创建新表
4. DESC student;                -- 确认表结构
```

---

> 关联知识点：[MySQL数据类型](05-MySQL数据类型.md)、[DDL表操作-修改](06-DDL表操作-修改.md)、[DDL表操作-删除](07-DDL表操作-删除.md)

---

**上一张**：[DDL数据库操作](03-DDL数据库操作.md) | **下一张**：[MySQL数据类型](05-MySQL数据类型.md)
