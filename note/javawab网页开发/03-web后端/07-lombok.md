# lombok

> 一句话概括：lombok 依赖可以通过注解减少代码复杂度，常用的三个注解是 @Data、@NoArgsConstructor、@AllArgsConstructor

---

## 一、lombok 是什么

**lombok 依赖可减少代码复杂度。**

实体类（POJO）里有大量"模板代码"——每个字段都要写 get/set 方法，还要写无参构造、全参构造。lombok 通过**注解**让这些代码在编译期自动生成，源码中只保留字段本身，简洁得多。

---

## 二、常用注解

| 注解 | 作用 |
|------|------|
| `@Data` | 为当前类里的数据自动生成 get/set 方法 |
| `@NoArgsConstructor` | 自动生成无参构造方法 |
| `@AllArgsConstructor` | 自动生成全参构造方法 |

---

## 三、使用示例

```java
@Data
@NoArgsConstructor
@AllArgsConstructor
public class User {
    private Integer id;
    private String name;
    private Integer age;
}
```

上面 3 个注解等效于（编译期自动生成）下面这些方法：

```java
public class User {
    private Integer id;
    private String name;
    private Integer age;

    public User() { }                                    // @NoArgsConstructor

    public User(Integer id, String name, Integer age) {  // @AllArgsConstructor
        this.id = id;
        this.name = name;
        this.age = age;
    }

    public Integer getId() { return id; }                // @Data 生成的 get/set
    public void setId(Integer id) { this.id = id; }
    public String getName() { return name; }
    public void setName(String name) { this.name = name; }
    public Integer getAge() { return age; }
    public void setAge(Integer age) { this.age = age; }
}
```

**使用效果**：写了 lombok 注解后，controller、service 中可以直接调用 `user.getName()`、`new User(id, name, age)` 等方法，如同手写一样。

---

## 四、注意事项

1. **必须先引入 lombok 依赖**：不引入依赖，注解不会生效
2. **`@Data` 生成的是 get/set 等通用方法**：如果某个方法需要特殊逻辑，仍需自己手写覆盖
3. **IDEA 需要支持 Lombok**：新版 IDEA 已内置支持；较老版本需安装 Lombok 插件
4. **注解写在实体类上**：lombok 解决的是"类里重复的模板方法"，一般用在实体类（POJO）上

---

## 五、总结

| 知识点 | 核心内容 |
|--------|----------|
| lombok | 通过注解减少代码复杂度的依赖 |
| `@Data` | 自动生成 get/set 方法 |
| `@NoArgsConstructor` | 自动生成无参构造 |
| `@AllArgsConstructor` | 自动生成全参构造 |
| 原理 | 编译期自动生成代码，源码中看不到 |

---

> 关联知识点：[HTTP 协议与请求响应](06-HTTP协议与请求响应.md) | [Java Stream 流](08-JavaStream流.md)

---

**上一张**：[← HTTP 协议与请求响应](06-HTTP协议与请求响应.md) | **下一张**：[Java Stream 流 →](08-JavaStream流.md)
