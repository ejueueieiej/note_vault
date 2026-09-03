# DDL 表操作 — 修改

> 对已有的表进行结构修改：添加字段、修改类型、改名、删除字段等。

---

## 速查表

| 操作 | 语法 |
|------|------|
| 添加字段 | `ALTER TABLE 表名 ADD 字段名 类型(长度) [COMMENT '注释'] [约束];` |
| 修改数据类型 | `ALTER TABLE 表名 MODIFY 字段名 新数据类型(长度);` |
| 修改字段名和类型 | `ALTER TABLE 表名 CHANGE 旧字段名 新字段名 类型(长度) [COMMENT '注释'];` |
| 删除字段 | `ALTER TABLE 表名 DROP 字段名;` |
| 修改表名 | `ALTER TABLE 表名 RENAME TO 新表名;` |

---

## 1. 添加字段

```sql
-- 添加一个电话字段
ALTER TABLE student ADD phone VARCHAR(11) COMMENT '电话号码';
```

执行后 `student` 表会多出一个 `phone` 字段。

---

## 2. 修改数据类型（MODIFY）

只修改字段的数据类型，不改名：

```sql
-- 将 phone 字段长度改为 20
ALTER TABLE student MODIFY phone VARCHAR(20);
```

> 注意：`MODIFY` 只能改类型，不能改字段名。

---

## 3. 修改字段名和类型（CHANGE）

同时修改字段名和数据类型：

```sql
-- 将 phone 改名为 tel，类型改为 CHAR(11)
ALTER TABLE student CHANGE phone tel CHAR(11) COMMENT '电话';
```

`CHANGE` 比 `MODIFY` 更强大，可以同时改名和改类型。

---

## 4. 删除字段（DROP）

```sql
-- 删除 tel 字段
ALTER TABLE student DROP tel;
```

> 注意：删除字段是**不可逆操作**，该字段下的所有数据会丢失。

---

## 5. 修改表名（RENAME TO）

```sql
-- 将 student 表改名为 stu
ALTER TABLE student RENAME TO stu;
```

---

## CHANGE vs MODIFY 对比

| 特性 | MODIFY | CHANGE |
|------|--------|--------|
| 修改字段名 | 不可以 | **可以** |
| 修改数据类型 | **可以** | **可以** |
| 修改注释 | 不可以 | **可以** |
| 语法复杂度 | 更简单 | 稍复杂 |

记忆口诀：**只改类型用 MODIFY，要改名字用 CHANGE**。

---

## 注意事项

1. 修改字段类型可能导致数据丢失（如从 `VARCHAR(100)` 改为 `VARCHAR(10)`，超长数据会被截断）
2. 删除字段前建议先备份表结构
3. 修改表名在生产环境中要谨慎，可能影响关联的应用程序

---

> 关联知识点：[DDL表操作-查询与创建](04-DDL表操作-查询与创建.md)、[DDL表操作-删除](07-DDL表操作-删除.md)

---

**上一张**：[约束Constraints](06-约束Constraints.md) | **下一张**：[DDL表操作-删除](08-DDL表操作-删除.md)
