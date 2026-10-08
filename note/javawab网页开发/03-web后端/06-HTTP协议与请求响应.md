# HTTP 协议与请求响应

> 一句话概括：HTTP 是规定浏览器与服务器之间数据传输规则的协议，基于"一次请求、一次响应"模型；在 Spring Boot 中，请求数据被封装为 HttpServletRequest，响应数据被封装为 HttpServletResponse

---

## 一、HTTP 协议是什么

**HTTP 协议（超文本传输协议）：规定浏览器和服务器之间数据传输的规则。**

浏览器发的叫**请求**，服务器回的叫**响应**——双方的"对话"必须遵循同一套规则，浏览器和服务器才能互相理解。

---

## 二、HTTP 协议的三大特点

| 特点 | 说明 |
|------|------|
| ① 基于 TCP 协议 | 面向连接，传输安全可靠 |
| ② 基于请求-响应模型 | 一次请求，一次响应，有来必有回 |
| ③ 请求与响应相互独立 | 每一次请求响应都是独立的，彼此之间没有记忆 |

**注意**：HTTP 本身是明文传输的，加密场景使用的是 HTTPS；这里说的"安全"指底层 TCP 保证了连接的可靠性。

---

## 三、请求与响应模型

```
浏览器 ────────── 请求（Request）─────────▶ 服务器
       ◀──────── 响应（Response）─────────
```

- **一次请求对应一次响应**：浏览器每发一次请求，服务器就回一次响应
- **相互独立**：上一次请求的情况不会被服务器"记住"——所以每次请求都要带上需要的信息

---

## 四、HTTP 请求数据获取

在浏览器发送请求时，web 服务器会自动对请求数据进行解析，并封装成对象 **HttpServletRequest**。

- 在调用 controller 方法时，该对象就已经被**自动传递**进来了
- 利用该对象里的 **get 方法**可以获取请求数据

```java
@RestController
public class UserController {

    @RequestMapping("/users")
    public String getUsers(HttpServletRequest request) {
        // getParameter 按参数名获取请求参数
        String name = request.getParameter("name");
        return "查询用户：" + name;
    }
}
```

**访问示例**：浏览器请求 `http://localhost:8080/users?name=张三`，controller 中 `request.getParameter("name")` 拿到的就是 `"张三"`。

| 步骤 | 发生了什么 |
|------|-----------|
| 1 | 浏览器发送请求（携带参数） |
| 2 | web 服务器解析请求数据，封装成 HttpServletRequest 对象 |
| 3 | 调用 controller 方法时自动传入该对象 |
| 4 | 调用 get 方法取出需要的数据 |

---

## 五、HTTP 响应数据获取

**同上，响应数据同样被封装成了对象 HttpServletResponse。**

- 在 controller 方法中同样可以直接接收该对象
- 可以通过它设置响应给浏览器的内容（如状态码、响应头、响应体）

**两种写法的关系**：直接用 `HttpServletResponse` 是"原始方式"；实际开发中更常用 `@RestController`，让方法的返回值直接作为响应体（见《三层架构与 @RestController》）。

---

## 六、注意事项

1. **HttpServletRequest / HttpServletResponse 由服务器创建**：不需要自己 new，controller 方法声明参数即可自动传入
2. **参数名要对应**：`getParameter("name")` 中的名称必须和请求中携带的参数名一致
3. **请求与响应相互独立**：不要把上一次请求的状态"想当然"地留到下一次请求中使用

---

## 七、总结

| 知识点 | 核心内容 |
|--------|----------|
| HTTP 协议 | 超文本传输协议，规定浏览器与服务器之间数据传输的规则 |
| 三大特点 | 基于 TCP、请求-响应模型（一次请求一次响应）、请求响应相互独立 |
| 请求数据获取 | 请求数据被自动封装为 `HttpServletRequest`，用 get 方法获取 |
| 响应数据获取 | 响应数据被封装为 `HttpServletResponse` |
| 自动传递 | 调用 controller 方法时，这两个对象已被自动传入 |

---

> 关联知识点：[架构模式与 Spring Boot](05-架构模式与SpringBoot.md) | [三层架构与 @RestController](09-三层架构与RestController.md)

---

**上一张**：[← 架构模式与 Spring Boot](05-架构模式与SpringBoot.md) | **下一张**：[lombok →](07-lombok.md)
