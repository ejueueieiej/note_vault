# DDL 数据库操作

> DDL 中对**数据库本身**的增删查用操作，包括查询、创建、删除和切换数据库。

---

## 速查表

| 操作 | 语法 |
|------|------|
| 查询所有数据库 | `SHOW DATABASES;` |
| 查询当前使用的数据库 | `SELECT DATABASE();` |
| 创建数据库 | `CREATE DATABASE [IF NOT EXISTS] 数据库名;` |
| 删除数据库 | `DROP DATABASE [IF EXISTS] 数据库名;` |
| 切换/使用数据库 | `USE 数据库名;` |

---

## 详细语法

### 1. 查询数据库

```sql
-- 查看 MySQL 中所有数据库
SHOW DATABASES;

-- 查看当前正在使用的数据库
SELECT DATABASE();
```

执行 `SHOW DATABASES;` 后会列出所有数据库，通常包含：
- `information_schema` — 元数据信息
- `mysql` — MySQL 系统库
- `performance_schema` — 性能监控
- `sys` — 系统视图
- 你自建的数据库

### 2. 创建数据库

```sql
-- 基础创建
CREATE DATABASE mydb;

-- 推荐写法：如果不存在才创建（防止报错）
CREATE DATABASE IF NOT EXISTS mydb;

-- 完整写法：指定字符集和排序规则
CREATE DATABASE IF NOT EXISTS mydb
    DEFAULT CHARSET utf8mb4
    COLLATE utf8mb4_general_ci;
```

参数说明：
- `IF NOT EXISTS`：可选，避免数据库已存在时报错
- `DEFAULT CHARSET`：可选，指定默认字符集（推荐 `utf8mb4`）
- `COLLATE`：可选，指定排序规则

### 3. 删除数据库

```sql
-- 删除指定数据库（不存在会报错）
DROP DATABASE mydb;

-- 推荐写法：如果存在才删除（防止报错）
DROP DATABASE IF EXISTS mydb;
```

### 4. 使用/切换数据库

```sql
-- 切换到指定数据库
USE mydb;
```

切换后，后续的所有表操作都在该数据库下执行。可以用 `SELECT DATABASE();` 确认当前数据库。

---

## 注意事项

1. **删除数据库是危险操作**，会永久删除该库下所有表和数据，生产环境慎用
2. 建议养成习惯：创建时加 `IF NOT EXISTS`，删除时加 `IF EXISTS`
3. `utf8mb4` 是推荐的字符集，支持 emoji 等 4 字节字符

---

## 执行顺序

```
1. net start mysql80          -- 启动服务
2. mysql -u root -p           -- 连接数据库
3. SHOW DATABASES;            -- 查看已有数据库
4. CREATE DATABASE mydb;      -- 创建新数据库
5. USE mydb;                  -- 切换到目标数据库
6. 后续进行表操作...
```

---

> 关联知识点：[SQL语句分类](02-SQL语句分类.md)、[DDL表操作-查询与创建](04-DDL表操作-查询与创建.md)

---

**上一张**：[SQL语句分类](02-SQL语句分类.md) | **下一张**：[DDL表操作-查询与创建](04-DDL表操作-查询与创建.md)
