# MyBatis 入门

> 一句话概括：MyBatis 是一款优秀的持久层框架，用于简化 JDBC 的开发；通过 Mapper 接口 + 注解即可完成增删改查（笔记中 JDBC 部分略过）

---

## 一、MyBatis 是什么

**MyBatis：一款优秀的持久层框架，简化 JDBC 的开发。**

| 概念 | 说明 |
|------|------|
| 持久层 | 即三层架构中的 dao 层，负责数据访问操作 |
| 解决什么问题 | 直接使用 JDBC 需要写大量重复代码（获取连接、设置参数、封装结果等），MyBatis 把这些工作自动化 |

**命名规范**：MyBatis 的持久层接口命名规范为 `XxxMapper`，也称为 **Mapper 接口**。

- 操作用户表 → `UserMapper`
- 操作订单表 → `OrderMapper`

---

## 二、快速入门三步

### 第 ① 步：创建工程时勾选依赖

创建 Spring Boot 工程时，勾选 **MySQL Driver**（数据库驱动）和 **MyBatis Framework**（SQL 相关依赖）。

### 第 ② 步：在配置文件中进行数据库配置

在 `resources` 中的 `application.properties` 下进行数据库配置：

```properties
spring.datasource.driver-class-name=com.mysql.cj.jdbc.Driver
spring.datasource.url=jdbc:mysql://localhost:3306/test
spring.datasource.username=root
spring.datasource.password=1234
```

| 配置项 | 作用 |
|--------|------|
| driver-class-name | 数据库驱动类 |
| url | 数据库连接地址（jdbc:mysql://主机:端口/数据库名） |
| username / password | 数据库账号与密码 |

### 第 ③ 步：创建 Mapper 接口

在 `mapper`（`dao`）包下创建接口，用 `@Mapper` 注解：

```java
@Mapper
public interface UserMapper {

    @Select("select * from user where id = #{id}")
    User findById(Integer id);
}
```

**@Mapper 的机制**：在应用程序运行时会**自动为接口创建实现类对象**，并且会**自动将实现类对象存入 IOC 容器中**。

**这解决了一个关键问题**：接口本身不能被实例化，而这里不需要自己写实现类——MyBatis 运行时自动生成，并把实现类交给 Spring 容器管理，controller / service 中直接 `@Autowired` 注入即可使用。

---

## 三、增删改查注解

| 注解 | 用途 |
|------|------|
| `@Select` | 查询 |
| `@Insert` | 新增 |
| `@Update` | 修改 |
| `@Delete` | 删除 |

**完整示例**：用户数据的增查操作。

```java
@Mapper
public interface UserMapper {

    @Select("select * from user where id = #{id}")
    User findById(Integer id);

    @Insert("insert into user(name, age) values(#{name}, #{age})")
    void insert(User user);
}
```

| 方法 | SQL | 说明 |
|------|-----|------|
| `findById(1)` | `select * from user where id = ?` | 查询一条记录，封装为 User 对象返回 |
| `insert(user)` | `insert into user(name, age) values(?, ?)` | 把 User 对象的数据写入数据库 |

---

## 四、注意事项

1. **Mapper 接口需要 @Mapper 注解**：没有它，运行时不会生成实现类、也不会存入 IOC 容器
2. **接口命名用 XxxMapper**：与表对应的实体类名称一致，如 User 表 → UserMapper
3. **SQL 中的 #{...} 是参数占位符**：用法见下一篇《MyBatis 参数传递与 XML 映射》
4. **数据库配置四件套不能少**：驱动类、url、用户名、密码，缺一个都连不上数据库

---

## 五、总结

| 知识点 | 核心内容 |
|--------|----------|
| MyBatis | 一款优秀的持久层框架，简化 JDBC 的开发 |
| Mapper 接口 | 持久层接口命名规范 XxxMapper |
| 第 ① 步 | 创建工程勾选 MySQL Driver、MyBatis Framework 依赖 |
| 第 ② 步 | application.properties 中配置数据库连接 |
| 第 ③ 步 | mapper（dao）包下创建接口，加 @Mapper 注解 |
| @Mapper 机制 | 运行时自动创建实现类对象，并自动存入 IOC 容器 |
| CRUD 注解 | @Select / @Insert / @Update / @Delete |

---

> 关联知识点：[IOC 与 DI 常用注解](11-IOC与DI常用注解.md) | [MyBatis 参数传递与 XML 映射](13-MyBatis参数传递与XML映射.md)

---

**上一张**：[← IOC 与 DI 常用注解](11-IOC与DI常用注解.md) | **下一张**：[MyBatis 参数传递与 XML 映射 →](13-MyBatis参数传递与XML映射.md)
