# DCL 数据控制语言

> DCL（Data Control Language）用于管理数据库用户，控制访问权限。开发人员了解即可，运维及维护人员需要重点掌握。

---

## 用户管理

所有用户信息都保存在 `mysql` 数据库的 `user` 表中。

### 1. 查询用户

```sql
-- 切换到 mysql 数据库
USE mysql;

-- 查询所有用户
SELECT * FROM user;
```

### 2. 创建用户

```sql
CREATE USER '用户名'@'主机名' IDENTIFIED BY '密码';
```

**说明：**
- `主机名` 指定该用户可以在哪台机器上登录
- 若主机名为 `'%'`，则代表可在**任意主机**访问

```sql
-- 示例：创建用户 itcast，只能在本机登录
CREATE USER 'itcast'@'localhost' IDENTIFIED BY '123456';

-- 示例：创建用户 itheima，可在任意主机登录
CREATE USER 'itheima'@'%' IDENTIFIED BY '123456';
```

### 3. 修改用户密码

```sql
ALTER USER '用户名'@'主机名' IDENTIFIED WITH mysql_native_password BY '新密码';
```

```sql
-- 示例：修改 itcast 用户的密码为 123123
ALTER USER 'itcast'@'localhost' IDENTIFIED WITH mysql_native_password BY '123123';
```

### 4. 删除用户

```sql
DROP USER '用户名'@'主机名';
```

```sql
-- 示例：删除 itheima 用户
DROP USER 'itheima'@'%';
```

---

## 权限控制

### 1. 查询权限

```sql
SHOW GRANTS FOR '用户名'@'主机名';
```

```sql
-- 示例：查询 itcast 用户的权限
SHOW GRANTS FOR 'itcast'@'localhost';
```

### 2. 授予权限

```sql
GRANT 权限列表 ON 数据库.表 TO '用户名'@'主机名';
```

**说明：**
- `*.*` 表示赋予该数据库**所有权限**
- `数据库名.*` 表示赋予该数据库下所有表的权限

```sql
-- 示例：授予 itcast 用户对 db1 数据库的所有权限
GRANT ALL ON db1.* TO 'itcast'@'localhost';

-- 示例：授予 itcast 用户对 db1 数据库的查询和修改权限
GRANT SELECT, UPDATE ON db1.* TO 'itcast'@'localhost';
```

### 3. 撤销权限

```sql
REVOKE 权限列表 ON 数据库.表 FROM '用户名'@'主机名';
```

```sql
-- 示例：撤销 itcast 用户对 db1 数据库的所有权限
REVOKE ALL ON db1.* FROM 'itcast'@'localhost';
```

---

## 常用权限速查表

| 权限 | 说明 |
|------|------|
| `ALL` / `ALL PRIVILEGES` | 所有权限 |
| `SELECT` | 查询数据 |
| `INSERT` | 插入数据 |
| `UPDATE` | 修改数据 |
| `DELETE` | 删除数据 |
| `CREATE` | 创建数据库/表 |
| `DROP` | 删除数据库/表 |
| `ALTER` | 修改表结构 |
| `INDEX` | 创建/删除索引 |
| `USAGE` | 无权限（登录用） |

---

## DCL 操作流程示例

```sql
-- 1. 创建用户
CREATE USER 'webuser'@'%' IDENTIFIED BY 'mypassword';

-- 2. 授予权限
GRANT SELECT, INSERT, UPDATE ON mydb.* TO 'webuser'@'%';

-- 3. 查看权限
SHOW GRANTS FOR 'webuser'@'%';

-- 4. 撤销权限（需要时）
REVOKE INSERT ON mydb.* FROM 'webuser'@'%';

-- 5. 删除用户（不需要时）
DROP USER 'webuser'@'%';
```

---

## DCL 用户管理速查表

| 操作 | 语法 |
|------|------|
| 查询用户 | `SELECT * FROM mysql.user;` |
| 创建用户 | `CREATE USER '用户名'@'主机名' IDENTIFIED BY '密码';` |
| 修改密码 | `ALTER USER '用户名'@'主机名' IDENTIFIED WITH mysql_native_password BY '新密码';` |
| 删除用户 | `DROP USER '用户名'@'主机名';` |
| 授予权限 | `GRANT 权限列表 ON 数据库.表 TO '用户名'@'主机名';` |
| 撤销权限 | `REVOKE 权限列表 ON 数据库.表 FROM '用户名'@'主机名';` |
| 查询权限 | `SHOW GRANTS FOR '用户名'@'主机名';` |

---

## SQL DQL 执行顺序

在学习 DCL 时，顺便回顾一下 DQL 的执行顺序，这对理解查询优化很重要。

### 编写顺序

```sql
SELECT ... FROM ... WHERE ... GROUP BY ... HAVING ... ORDER BY ... LIMIT
```

### 执行顺序

```
① FROM 表
② WHERE ...
③ GROUP BY
④ 字段（SELECT）
⑤ ORDER BY / LIMIT
```

**说明：**
- 编写顺序是按照语法写的顺序
- 执行顺序是 MySQL 实际执行的顺序
- `WHERE` 在 `GROUP BY` 之前执行，所以 `WHERE` 中不能使用分组函数
- `HAVING` 在 `GROUP BY` 之后执行，可以使用分组函数

---

## DCL 知识总结

```
DCL 操作
├── 用户管理
│   ├── CREATE USER      -- 创建用户
│   ├── ALTER USER        -- 修改密码
│   ├── DROP USER         -- 删除用户
│   └── SELECT FROM mysql.user -- 查询用户
└── 权限管理
    ├── GRANT            -- 授予权限
    ├── REVOKE           -- 撤销权限
    └── SHOW GRANTS      -- 查询权限
```

---

> 关联知识点：[SQL语句分类](02-SQL语句分类.md)（了解 DCL 在 SQL 分类中的位置）

---

**上一张**：[GROUP BY 分组查询](14-GROUPBY分组查询.md) | **下一张**：[函数](16-函数.md)
