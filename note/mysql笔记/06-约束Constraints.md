# 约束（Constraints）

> 约束是作用于表中字段上的规则，用于限制表中存储的数据，保证数据的正确性、有效性和完整性。

---

## 约束分类速查表

| 约束类型 | 关键字 | 说明 |
|---------|--------|------|
| 非空约束 | `NOT NULL` | 限制数据不能为 NULL |
| 唯一约束 | `UNIQUE` | 限制该字段所有数据必须唯一 |
| 主键约束 | `PRIMARY KEY` | 主键是一行数据的唯一标识（隐含非空+唯一） |
| 默认约束 | `DEFAULT` | 保存数据时，若没有指定值则采用默认值 |
| 检查约束 | `CHECK` | 保证字段值满足某个条件 |
| 外键约束 | `FOREIGN KEY` | 用来让两张表的数据之间建立连接，保证数据的一致性和完整性 |

---

## 1. 非空约束（NOT NULL）

限制字段值不能为 NULL。

```sql
-- 建表时添加非空约束
CREATE TABLE student (
    id INT PRIMARY KEY,
    name VARCHAR(50) NOT NULL  -- name 字段不允许为空
);

-- 插入 NULL 会报错
INSERT INTO student VALUES (1, NULL);  -- 错误！
```

---

## 2. 唯一约束（UNIQUE）

限制字段值必须唯一，不能重复。

```sql
CREATE TABLE student (
    id INT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    phone VARCHAR(11) UNIQUE  -- phone 字段不能重复
);

INSERT INTO student VALUES (1, '张三', '13800138000');
INSERT INTO student VALUES (2, '李四', '13800138000');  -- 错误！phone 重复
```

---

## 3. 主键约束（PRIMARY KEY）

主键是表中每一行数据的唯一标识，隐含 **非空 + 唯一**。

```sql
CREATE TABLE student (
    id INT PRIMARY KEY,  -- 主键
    name VARCHAR(50)
);

-- 主键推荐使用自增
CREATE TABLE student (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50)
);
```

---

## 4. 默认约束（DEFAULT）

若未指定字段值，则自动使用默认值。

```sql
CREATE TABLE student (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    gender VARCHAR(2) DEFAULT '男'  -- 默认值为'男'
);

-- 不指定 gender 时，自动填入'男'
INSERT INTO student (id, name) VALUES (1, '张三');
```

---

## 5. 检查约束（CHECK）

保证字段值满足某个条件（MySQL 8.0.16+ 支持）。

```sql
CREATE TABLE student (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    age INT CHECK (age >= 0 AND age <= 150)
);

INSERT INTO student VALUES (1, '张三', 200);  -- 错误！age 不满足条件
```

---

## 6. 外键约束（FOREIGN KEY）

用来让两张表的数据之间建立连接，保证数据的一致性和完整性。

### 基本概念

- **子表**：包含外键的表
- **父表**：被关联的表（外键指向的表）
- 外键只能连接另一个表中的**主键**

### 示例：员工表与部门表

```sql
-- 父表：部门表
CREATE TABLE dept (
    id INT PRIMARY KEY,
    dept_name VARCHAR(50)
);

-- 子表：员工表（外键关联部门表）
CREATE TABLE emp (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    dept_id INT,
    FOREIGN KEY (dept_id) REFERENCES dept(id)
);
```

| emp.id | emp.name | emp.dept_id | dept.id | dept.dept_name |
|--------|----------|-------------|---------|----------------|
| 1 | 张三 | 1 | 1 | 研发部 |
| 2 | 李四 | 2 | 2 | 市场部 |
| 3 | 王五 | 1 | 1 | 研发部 |

### 添加外键的两种方式

**方式一：建表时添加**

```sql
CREATE TABLE emp (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    dept_id INT,
    CONSTRAINT fk_emp_dept FOREIGN KEY (dept_id) REFERENCES dept(id)
);
```

**方式二：通过 ALTER TABLE 添加**

```sql
ALTER TABLE emp
ADD CONSTRAINT fk_emp_dept
FOREIGN KEY (dept_id) REFERENCES dept(id);
```

### 删除外键

```sql
ALTER TABLE emp DROP FOREIGN KEY fk_emp_dept;
```

---

## 7. 外键删除/更新行为

当父表中的记录被删除或更新时，子表中的外键记录如何处理？

| 行为 | 说明 |
|------|------|
| `NO ACTION` / `RESTRICT` | 当父表中删除/更新对应记录时，首先检查是否有对应子记录，如果有则**不允许**操作 |
| `CASCADE` | 当父表中删除/更新对应记录时，**同步删除/更新**子表中的对应记录 |
| `SET NULL` | 当父表中删除/更新对应记录时，将子表中外键字段设为 `NULL` |
| `SET DEFAULT` | 当父表中删除/更新对应记录时，将子表中外键字段设为默认值 |

### 示例：级联删除

```sql
-- 创建表时指定级联删除
CREATE TABLE emp (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    dept_id INT,
    FOREIGN KEY (dept_id) REFERENCES dept(id)
        ON DELETE CASCADE  -- 删除部门时，同步删除该部门的员工
        ON UPDATE CASCADE  -- 更新部门ID时，同步更新员工的部门ID
);
```

---

## 约束总结

```
约束
├── 非空约束 NOT NULL        → 字段不能为 NULL
├── 唯一约束 UNIQUE          → 字段值不能重复
├── 主键约束 PRIMARY KEY     → 唯一标识一行（非空+唯一）
├── 默认约束 DEFAULT         → 未指定时使用默认值
├── 检查约束 CHECK           → 满足指定条件
└── 外键约束 FOREIGN KEY     → 建立表间关联，保证数据完整性
    ├── NO ACTION/RESTRICT  → 拒绝操作
    ├── CASCADE             → 级联删除/更新
    ├── SET NULL            → 设为 NULL
    └── SET DEFAULT         → 设为默认值
```

---

## 注意事项

1. 一个表可以有**多个** `UNIQUE` 约束，但只能有**一个**主键
2. 外键约束会**影响性能**，高并发场景需谨慎使用
3. 删除外键前需要先获取外键名称（`SHOW CREATE TABLE 表名`）
4. `CHECK` 约束在 MySQL 8.0.16 之前版本会被**忽略**

---

## 常见错误

| 错误场景 | 原因 | 解决方案 |
|---------|------|---------|
| 插入数据报 Duplicate entry | 违反 UNIQUE 约束 | 检查数据是否重复 |
| Cannot add foreign key constraint | 数据类型不匹配或父表无主键 | 确保外键字段与主键类型一致 |
| Cannot delete parent row | 违反外键约束（默认 RESTRICT） | 先删除子表数据，或设置 CASCADE |

---

> 关联知识点：[DDL表操作-删除](07-DDL表操作-删除.md)（了解 TRUNCATE 与外键的关系）

---

**上一张**：[MySQL数据类型](05-MySQL数据类型.md) | **下一张**：[DDL表操作-修改](07-DDL表操作-修改.md)
