# 单元测试与 JUnit

> 一句话概括：单元测试是针对最小的功能单元（通常是一个方法）编写测试代码验证其正确性；JUnit 是最流行的 Java 测试框架，提供了一系列测试注解

---

## 一、什么是单元测试

**单元测试：针对最小的功能单元，编写测试代码对其正确性进行测试。**

- **最小功能单元**：在 Java 中一般就是**一个方法**
- **怎么测**：为该方法编写测试代码，给定输入，断言输出符合预期

**意义**：改完代码跑一遍测试，立刻知道有没有把原有功能改坏——测试代码就是项目的"安全网"。

---

## 二、JUnit 是什么

**JUnit：最流行的 Java 测试框架之一。**

| 特点 | 说明 |
|------|------|
| ① 测试代码与源代码分开 | 测试类放在 `src/test/java`，与主程序彻底分离，便于维护 |
| ② 支持自动化测试 | 可根据需要一键运行全部测试，无需人工逐个验证 |
| ③ 自动分析结果、产出报告 | 自动判断每个测试通过/失败，生成测试报告 |

**使用前提**：项目中要引入 JUnit 依赖（坐标见《Maven 坐标与依赖》，scope 一般设为 `test`）。

```xml
<dependency>
    <groupId>org.junit.jupiter</groupId>
    <artifactId>junit-jupiter</artifactId>
    <version>5.9.3</version>
    <scope>test</scope>
</dependency>
```

---

## 三、第一个单元测试

```java
public class UserServiceTest {

    @Test
    public void testGetName() {
        UserService userService = new UserService();
        String name = userService.getName(1);
        Assertions.assertEquals("张三", name);
    }
}
```

**三步理解**：

| 步骤 | 代码 | 说明 |
|------|------|------|
| 1. 标记测试方法 | `@Test` | 告诉 JUnit："这是一个测试，运行时请执行我" |
| 2. 调用被测方法 | `userService.getName(1)` | 像普通代码一样调用 |
| 3. 断言结果 | `Assertions.assertEquals(期望值, 实际值)` | 实际值与期望值不一致时，测试判定为失败 |

**测试类的放置位置**：`src/test/java` 下，与主程序包结构对应。

---

## 四、常用注解速查

| 注解 | 作用 |
|------|------|
| `@Test` | 标记一个方法为单元测试 |
| `@BeforeAll` | 在所有测试方法开始之前执行（只执行一次） |
| `@AfterAll` | 在所有测试方法结束之后执行（只执行一次） |
| `@BeforeEach` | 在每一个测试方法开始之前执行 |
| `@AfterEach` | 在每一个测试方法结束之后执行 |
| `@ParameterizedTest` | 参数化测试：同一个方法用多组参数各跑一遍 |
| `@ValueSource` | 为参数化测试提供参数来源 |

**执行顺序示意**：

```
@BeforeAll
   ├── @BeforeEach → @Test ① → @AfterEach
   ├── @BeforeEach → @Test ② → @AfterEach
   └── @BeforeEach → @Test ③ → @AfterEach
@AfterAll
```

**典型用途**：`@BeforeEach` 里初始化对象（保证每个测试从干净状态开始），`@AfterEach` 里释放资源。

---

## 五、参数化测试示例

一组逻辑想用多组数据验证时，不必写多个测试方法：

```java
@ParameterizedTest
@ValueSource(strings = {"张三", "李四", "王五"})
public void testNameNotEmpty(String name) {
    Assertions.assertTrue(name.length() > 0);
}
```

| 注解 | 配合关系 |
|------|---------|
| `@ParameterizedTest` | 声明这是参数化测试，方法要带参数 |
| `@ValueSource` | 提供参数来源（如 strings / ints 数组） |

**含义**：`@ValueSource` 提供了 3 个字符串，测试方法就会被执行 3 次，每次传入一个值。

---

## 六、注意事项

1. **`@BeforeAll` / `@AfterAll` 修饰的方法必须是静态方法（static）**：它们在所有测试之前/之后各执行一次，此时还没有测试实例
2. **测试类命名约定**：一般命名为 `XxxTest`，放在 `src/test/java` 下
3. **JUnit 依赖的 scope 为 `test`**：它只在测试阶段生效，不会打进最终包
4. **一个测试方法只验证一件事**：断言太多会导致失败时难以定位问题
5. **断言要用 `Assertions` 工具类**：不要用 `System.out.println` 手动"肉眼看结果"，那不是自动化测试

---

## 七、总结

| 知识点 | 核心内容 |
|--------|----------|
| 单元测试 | 针对最小功能单元（方法）编写测试代码验证正确性 |
| JUnit | 最流行的 Java 测试框架：代码分离、自动化、自动产出报告 |
| 核心注解 | `@Test`（测试）、`@BeforeAll/@AfterAll`（全体前后一次）、`@BeforeEach/@AfterEach`（每个前后）、`@ParameterizedTest + @ValueSource`（参数化） |
| 前置依赖 | 引入 JUnit 依赖，scope 为 test |

---

> 关联知识点：[Maven 依赖范围与常见问题](03-Maven依赖范围与常见问题.md) | [架构模式与 Spring Boot](05-架构模式与SpringBoot.md)

---

**上一张**：[← Maven 依赖范围与常见问题](03-Maven依赖范围与常见问题.md) | **下一张**：[架构模式与 Spring Boot →](05-架构模式与SpringBoot.md)
