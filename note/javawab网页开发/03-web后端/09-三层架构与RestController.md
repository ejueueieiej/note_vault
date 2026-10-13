# 三层架构与 @RestController

> 一句话概括：三层架构把 Web 项目拆分为 controller（控制层）、service（业务逻辑层）、dao（持久层）；@RestController 是标记控制层类、把返回值直接作为 HTTP 响应体的注解

---

## 一、为什么要分层

如果把"接收请求、处理业务、读写数据库"全部写在一个类里：

- 请求参数、业务规则、SQL 混在一起，一个方法几百行
- 改一处业务逻辑，可能牵连请求处理和数据库代码

**解决方式**：按照职责把代码拆分为三层——这就是**三层架构**。

---

## 二、三层架构

| 层            | 名称         | 职责                      |
| ------------ | ---------- | ----------------------- |
| `controller` | 控制层        | 接收前端发起的请求，对请求进行处理，并响应数据 |
| `service`    | 业务逻辑层      | 处理具体的业务逻辑               |
| `dao`        | 持久层（数据访问层） | 负责数据访问操作                |

**职责边界速记**：

- controller：只做"接和回"——接请求、回响应，不写业务规则
- service：业务规则都在这里（如"下单前先校验库存"）
- dao：只与数据库打交道（增删改查）

**一次请求的流转**：

```
浏览器 ──▶ controller ──▶ service ──▶ dao ──▶ 数据库
       ◀── 响应数据 ◀── 业务结果 ◀── 查询结果 ◀──
```

---

## 三、@RestController 注解

**@RestController = @Controller + @ResponseBody**

| 作用 | 说明 |
|------|------|
| 标记控制器 | 用来标记一个类，让它成为一个处理 HTTP 请求的控制器 |
| 直接返回响应体 | 并把所有方法的返回值直接作为 HTTP 响应体返回 |

```java
@RestController
public class UserController {

    @RequestMapping("/users")
    public List<String> list() {
        return List.of("张三", "李四", "王五");
    }
}
```

**效果**：访问 `/users` 时，方法返回的 `List` 会被自动转换为 JSON（`["张三","李四","王五"]`）作为响应体返回给浏览器——无需手动往 `HttpServletResponse` 里写数据。

**和 @Controller 的关系**：`@Controller` 只管"标记为控制器"；加上 `@ResponseBody`（或直接用 `@RestController`）后，返回值才直接作为响应体。

---

## 四、注意事项

1. **@RestController 一般加在控制层的类上**：一个 controller 类对应一组相关的接口
2. **返回值会直接作为响应体**：方法里 return 的对象会被转成 JSON，不再是"视图名称"
3. **类要放在能被扫描到的包下**：Spring Boot 默认扫描启动类所在包及其子包
4. **分层是第一原则**：controller 里不要直接写 SQL，业务规则也不要写在 controller 里——那是 service 的职责

---

## 五、总结

| 知识点 | 核心内容 |
|--------|----------|
| 三层架构 | controller（控制层）、service（业务逻辑层）、dao（持久层） |
| 请求流转 | 浏览器 → controller → service → dao → 数据库 |
| `@RestController` | 标记一个类为处理 HTTP 请求的控制器 |
| 核心特性 | 所有方法的返回值直接作为 HTTP 响应体返回（通常转为 JSON） |
| 本质 | @Controller + @ResponseBody |

---

> 关联知识点：[HTTP 协议与请求响应](06-HTTP协议与请求响应.md) | [分层解耦与 IOC/DI](10-分层解耦与IOC-DI.md)

---

**上一张**：[← Java Stream 流](08-JavaStream流.md) | **下一张**：[分层解耦与 IOC/DI →](10-分层解耦与IOC-DI.md)
