# IOC 与 DI 常用注解

> 一句话概括：IOC 的注解家族包括 @Component 及其派生注解 @Controller/@Service/@Repository；当容器中存在多个同类型 Bean 时，用 @Primary、@Autowired + @Qualifier 或 @Resource 指定注入哪一个

---

## 一、IOC 注解家族

把类交给 IOC 容器管理，除了通用的 `@Component`，Spring 还提供三个"语义化"的派生注解：

| 注解 | 使用位置 | 说明 |
|------|---------|------|
| `@Component` | 任意层 | 通用注解：代表把这个类交给 IOC 容器管理 |
| `@Controller` | 控制层 | 标记 controller 层的类 |
| `@Service` | 业务逻辑层 | 标记 service 层的类 |
| `@Repository` | 数据访问层 | 标记 dao 层的类 |

```java
@RestController        // 控制层
public class UserController { ... }

@Service               // 业务逻辑层
public class UserServiceImpl implements UserService { ... }

@Repository            // 数据访问层
public class UserDaoImpl implements UserDao { ... }
```

**关系速记**：`@Controller`、`@Service`、`@Repository` 在功能上都等价于 `@Component`，区别只是"语义"——让人一眼看出这个类属于哪一层。

---

## 二、DI 的问题：多个同类型 Bean

`@Autowired` 默认按**类型**注入。如果容器中存在多个同类型的 Bean：

```java
@Service
public class UserServiceImpl implements UserService { ... }

@Service
public class UserServiceImplV2 implements UserService { ... }
```

此时注入 `UserService` 类型时，容器不知道该选哪一个，启动就会报错（找不到唯一的 Bean）。

---

## 三、三种解决方案

### 方案一：@Primary —— 默认首选

在其中一个实现类上标注，声明"默认注入我"：

```java
@Primary
@Service
public class UserServiceImpl implements UserService { ... }
```

### 方案二：@Autowired + @Qualifier —— 按名称点名

```java
@Autowired
@Qualifier("userServiceImplV2")
private UserService userService;
```

`@Qualifier` 中写的是 Bean 的名称（类名首字母小写）。

### 方案三：@Resource —— 按名称注入

```java
@Resource(name = "userServiceImplV2")
private UserService userService;
```

`@Resource` 直接按名称找 Bean，属于 Java 标准提供的注解。

---

## 四、三种方案对比

| 方案 | 写法 | 特点 |
|------|------|------|
| `@Primary` | 加在实现类上 | 标记默认首选，注入处代码不变 |
| `@Autowired + @Qualifier` | 加在注入点上，按名称指定 | 精确点名，适合"个别位置特殊对待" |
| `@Resource` | 加在注入点上，按名称注入 | 直接按名称，写法最简洁 |

**优先级**：`@Qualifier` / `@Resource` 明确了名称更精确；同时存在时，点名指定的优先于 `@Primary`。

---

## 五、注意事项

1. **Bean 的名称默认是类名首字母小写**：`UserServiceImpl` 对应的 Bean 名是 `userServiceImpl`，`@Qualifier` / `@Resource` 中要写这个名字
2. **@Primary 只能有一个**：多个实现类都标 `@Primary` 同样会冲突
3. **能用 @Primary 就不必处处点名**：如果某个实现 90% 的场景都用它，标 `@Primary` 最省事
4. **@Repository 等派生注解只需选一个**：明确层级语义即可，不必和 @Component 同时加

---

## 六、总结

| 知识点 | 核心内容 |
|--------|----------|
| IOC 注解家族 | `@Component` 通用；`@Controller`、`@Service`、`@Repository` 是语义化派生注解 |
| 多 Bean 问题 | 同类型 Bean 有多个时，`@Autowired` 按类型注入会无法选择 |
| 解决方案 | ① `@Primary`（默认首选）② `@Autowired + @Qualifier`（按名称点名）③ `@Resource`（按名称注入） |
| Bean 名称 | 默认类名首字母小写 |

---

> 关联知识点：[分层解耦与 IOC/DI](10-分层解耦与IOC-DI.md) | [MyBatis 入门](12-MyBatis入门.md)

---

**上一张**：[← 分层解耦与 IOC/DI](10-分层解耦与IOC-DI.md) | **下一张**：[MyBatis 入门 →](12-MyBatis入门.md)
