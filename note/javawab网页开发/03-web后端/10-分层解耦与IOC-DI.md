# 分层解耦与 IOC/DI

> 一句话概括：设计原则是"低耦合、高内聚"；为降低各层之间的耦合度，Spring 用 IOC 容器统一创建、管理对象（Bean），并用 DI 把依赖注入到需要的地方

---

## 一、耦合与内聚

| 概念 | 定义 |
|------|------|
| 耦合 | 衡量软件中各个层/模块之间的依赖关联程度 |
| 内聚 | 各个模块内部的功能联系 |

**设计原则：低耦合，高内聚。**

- **低耦合**：模块之间尽量少牵扯——改 A 不影响 B
- **高内聚**：一个模块内部只做一件事——职责集中、纯粹

**生活化类比**：一家餐厅里，厨师只做菜（高内聚）；服务员点单、传菜、结账各司其职，角色之间通过"菜单"这种简单约定协作（低耦合）。如果服务员要做菜、厨师要结账，就乱套了。

---

## 二、问题：层与层之间直接创建对象

在 controller 中直接 `new` service、service 中直接 `new` dao，虽然能跑，但耦合度高：

```java
public class UserController {
    private UserService userService = new UserServiceImpl();  // 直接创建，强依赖
}
```

**问题场景**：service 的实现类换了一个（如换成 `UserServiceImplV2`），所有 `new` 过它的地方都要跟着改。

**改进思路**：为降低各层之间耦合度，一般不直接跨层调用创建对象，会使用一个**容器**来创建、存储对象——把"创建权"交出去。

---

## 三、控制反转（IOC）

**控制反转（IOC）：Spring 框架中第一大特性，对象的创建控制权由程序自身转移到外部容器。**

- **反转前**：谁需要对象，谁自己 new（控制权在程序手里）
- **反转后**：容器负责创建对象，程序需要时"找容器要"（控制权交给容器）

**IOC 容器中创建、管理的对象，称为 Bean 对象。**

---

## 四、依赖注入（DI）

**依赖注入（DI）：容器为应用程序提供运行时，所依赖的资源。**

- 简单说：容器把自己创建好的 Bean，**注入**（赋值）到需要它的对象中
- controller 需要 service —— 容器把 service 注入给 controller
- service 需要 dao —— 容器把 dao 注入给 service

**IOC 与 DI 的关系**：

| | IOC（控制反转） | DI（依赖注入） |
|------|----------------|----------------|
| 关注点 | 对象的**创建权**归谁 | 依赖的**提供方式** |
| 回答的问题 | 对象由谁创建、谁管理 | 需要依赖时怎么拿到 |
| 一句话 | 创建权交给容器 | 容器把依赖送上门 |

---

## 五、完整示例：交给容器管理

```java
// 1. 两层都用 @Component 交给 IOC 容器管理
@Component
public class UserServiceImpl implements UserService {
    // 业务逻辑实现
}

@RestController
public class UserController {

    // 2. @Autowired：运行时自动查询该类型的 Bean 对象并注入
    @Autowired
    private UserService userService;

    @RequestMapping("/users")
    public List<String> list() {
        return userService.list();
    }
}
```

| 注解 | 作用 |
|------|------|
| `@Component` | 加在实现类上（而非接口），代表已经将这个类交给 IOC 容器进行管理 |
| `@Autowired` | 应用程序运行时，会自动查询该类型的 Bean 对象并注入 |

**改进效果**：controller 里不再出现 `new UserServiceImpl()`。将来换实现类，只需要把新实现类交给容器管理，controller 代码一行都不用改——耦合度大幅降低。

---

## 六、注意事项

1. **`@Component` 加在实现类上，而不是接口上**：容器要管理的是"能被创建的具体对象"
2. **注入的是容器中的 Bean**：如果某个类没被容器管理（没加 `@Component` 等注解），`@Autowired` 注入时会报找不到 Bean
3. **IOC 不是"不用自己写代码"**：业务代码照写，只是"对象的创建与管理"这件事交给了容器
4. **多个同类型 Bean 时按类型注入会冲突**：解决办法见下一篇《IOC 与 DI 常用注解》

---

## 七、总结

| 知识点 | 核心内容 |
|--------|----------|
| 耦合 / 内聚 | 层与层之间的依赖关联程度 / 模块内部的功能联系 |
| 设计原则 | 低耦合，高内聚 |
| IOC 控制反转 | 对象的创建控制权由程序自身转移到外部容器（Spring 第一大特性） |
| Bean 对象 | IOC 容器中创建、管理的对象 |
| DI 依赖注入 | 容器为应用程序提供运行时所需的依赖资源 |
| 实现注解 | `@Component` 交给容器管理，`@Autowired` 自动查询并注入 |

---

> 关联知识点：[三层架构与 @RestController](09-三层架构与RestController.md) | [IOC 与 DI 常用注解](11-IOC与DI常用注解.md)

---

**上一张**：[← 三层架构与 @RestController](09-三层架构与RestController.md) | **下一张**：[IOC 与 DI 常用注解 →](11-IOC与DI常用注解.md)
