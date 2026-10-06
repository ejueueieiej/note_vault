# MyBatis 参数传递与 XML 映射

> 一句话概括：SQL 语句中用 #{} 占位符接收方法参数（不要硬编码），参数名不一致时用 @Param 固定；也可以用 XML 映射文件配置 SQL，需要遵守文件同名、namespace 一致、id 与方法名一致三条规则

---

## 一、SQL 语句传递参数

在 Java 中执行 SQL 语句时，直接写死值的做法是不可取的。

### 1.1 硬编码写法（不推荐）

```java
@Delete("delete from user where id = 1")
void deleteById();
```

**问题**：id 被写死在 SQL 字符串里，这个方法永远只能删 id=1 的用户——**硬编码，不推荐**。

### 1.2 #{} 占位符写法（推荐）

```java
@Delete("delete from user where id = #{id}")
void deleteById(Integer id);
```

**#{} 的工作方式**：MyBatis 会用方法参数**替换**掉 `#{id}` 占位符——调用 `deleteById(5)` 时，实际执行的 SQL 相当于 `delete from user where id = 5`。

### 1.3 参数名不一致时：@Param 固定

**规则**：`#{}` 中的名称与方法参数名**尽量保持相同**。如果实在不同，可以用 `@Param("名称")` 对参数进行固定：

```java
@Delete("delete from user where id = #{userId}")
void deleteById(@Param("userId") Integer id);
```

| 写法 | #{} 中的名称参考 |
|------|----------------|
| 不加 @Param | 方法参数名（`id` 对应 `#{id}`） |
| 加 @Param("userId") | 以 @Param 中指定的名称为准（`#{userId}`） |

---

## 二、XML 映射配置

除了注解，MyBatis 还可以通过 **XML 映射文件**配置 SQL 语句。

### 2.1 三条规则

| 规则 | 要求 |
|------|------|
| ① 文件名称 | XML 文件名称与 Mapper 接口一致（**同包同名**） |
| ② namespace | XML 的 `namespace` 属性与 Mapper 接口**全限定名**一致 |
| ③ id | XML 映射文件中 SQL 语句的 `id` 与 Mapper 接口中的**方法名**一致 |

**同包同名怎么落地**：接口在 `com.example.mapper.UserMapper`，则 XML 放在 `resources/com/example/mapper/` 目录下（与接口相同的包路径），文件名为 `UserMapper.xml`。

### 2.2 示例

**Mapper 接口**：

```java
@Mapper
public interface UserMapper {
    User findById(Integer id);
}
```

**UserMapper.xml**：

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<!DOCTYPE mapper PUBLIC "-//mybatis.org//DTD Mapper 3.0//EN"
        "http://mybatis.org/dtd/mybatis-3-mapper.dtd">
<mapper namespace="com.example.mapper.UserMapper">
    <select id="findById" resultType="com.example.pojo.User">
        select * from user where id = #{id}
    </select>
</mapper>
```

| 配置项 | 对应关系 |
|--------|---------|
| `namespace="com.example.mapper.UserMapper"` | Mapper 接口的全限定名 |
| `<select id="findById">` | 接口中的方法名 `findById` |
| `resultType` | 查询返回的单条记录所封装出的类型 |

### 2.3 resultType 是什么

**resultType：表示查询返回的单条记录所封装的类型。**

- 查出一行用户数据 → 封装成一个 `User` 对象 → `resultType` 写 User 的全限定名
- 查的是数字（如 count）→ resultType 写 `Integer`

---

## 三、注解 vs XML

| 对比维度 | 注解方式 | XML 映射方式 |
|----------|---------|-------------|
| 写法 | SQL 直接写在注解里，简洁直观 | SQL 与 Java 代码分离 |
| 适合场景 | 简单的增删改查语句 | 复杂 SQL（如动态 SQL） |
| 一致性要求 | 参数名与 #{} 对齐 | 文件名、namespace、id 三处必须对齐 |

**学习建议**：简单语句先用注解上手；遇到需要 XML 的场景时，牢记"三处一致"。

---

## 四、注意事项

1. **严禁在 SQL 中拼接具体值（硬编码）**：一律用 `#{}` 占位，由方法参数替换
2. **参数名尽量与 #{} 相同**：不同则用 `@Param("名称")` 固定，否则运行时会报参数找不到
3. **XML 的三条规则缺一不可**：文件名、namespace、id 任何一处对不上，启动时就会报错
4. **XML 放在 resources 下相同的包路径中**：保证与 Mapper 接口"同包同名"
5. **resultType 写的是"单条记录"的类型**：不是 List 的类型——MyBatis 会自动把多条记录装进集合

---

## 五、总结

| 知识点 | 核心内容 |
|--------|----------|
| 硬编码 | 把值写死在 SQL 里，不推荐 |
| #{} 占位符 | 用方法参数替换占位符，动态传参 |
| @Param | 参数名不一致时用其固定参数名 |
| XML 三条规则 | 文件同包同名、namespace 全限定名一致、id 与方法名一致 |
| resultType | 查询返回的单条记录所封装的类型 |

---

> 关联知识点：[MyBatis 入门](12-MyBatis入门.md)

---

**上一张**：[← MyBatis 入门](12-MyBatis入门.md) | **下一张**：无
