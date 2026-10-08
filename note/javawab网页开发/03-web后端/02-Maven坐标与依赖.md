# Maven 坐标与依赖

> 一句话概括：Maven 坐标是资源（jar）的唯一标识，通过它可以唯一定位资源位置，也是在 pom.xml 中引入项目依赖的方式

---

## 一、什么是 Maven 坐标

**Maven 坐标：资源（jar）的唯一标识，通过其可唯一定位资源位置。**

两个用途：

1. **定义当前项目**：每个 Maven 项目自身也由一组坐标标识
2. **引入依赖**：在 pom.xml 中通过坐标声明项目需要的 jar 包

**生活化类比**：坐标就像现实中的"完整地址"——省 + 市 + 街道，三者组合起来才能唯一定位到一栋房子。少一个要素，Maven 就找不到这个 jar 包。

---

## 二、坐标的三要素

| 要素 | 含义 | 举例 |
|------|------|------|
| `groupId` | 当前项目隶属组织（一般是域名反写） | `org.junit.jupiter` |
| `artifactId` | 定义当前项目名称 | `junit-jupiter` |
| `version` | 项目版本号 | `5.9.3` |

**域名反写怎么理解**：假如组织官网是 `junit.org`，反写后就是 `org.junit`；公司官网若是 `example.com`，坐标中一般写 `com.example`。

**三要素缺一不可**：只写 groupId 和 artifactId 无法确定版本，只写名称也无法确定归属组织，三者组合才能唯一定位一个 jar 资源。

---

## 三、在 pom.xml 中配置依赖

引入依赖：在 pom.xml 文件中的 `<dependencies>` 标签中配置。

```xml
<dependencies>
    <!-- 引入 JUnit 测试依赖 -->
    <dependency>
        <groupId>org.junit.jupiter</groupId>
        <artifactId>junit-jupiter</artifactId>
        <version>5.9.3</version>
    </dependency>
</dependencies>
```

| 标签 | 作用 |
|------|------|
| `<dependencies>` | 依赖列表容器，一个项目可以引入多个依赖 |
| `<dependency>` | 一个具体的依赖，内部用三要素坐标描述 |

**配置完成后**：IDEA 检测到 pom.xml 变化，会自动把 jar 包下载到本地仓库并加入项目的类路径，代码中即可直接使用。

---

## 四、传递依赖

**传递依赖：项目 A 依赖项目 B，而项目 B 又依赖项目 C，那么 Maven 会自动把项目 C 也传递引入到项目 A 中。**

```
项目 A ──依赖──▶ 项目 B ──依赖──▶ 项目 C
   ▲                                 │
   └────── Maven 自动传递引入 ◀───────┘
```

**意义**：引入一个依赖时，不必手动把它"依赖的依赖"逐个写全，Maven 会自动帮你补齐——这也是依赖管理省心的地方。

**注意**：传递依赖也可能带来问题——同一个 jar 包被不同依赖以不同版本传递进来时，会出现依赖冲突（见下一篇《Maven 依赖范围与常见问题》）。

---

## 五、注意事项

1. **坐标三要素要写全**：groupId、artifactId、version 缺一不可
2. **依赖要写在 `<dependencies>` 内部**：直接写在 `<project>` 下是无效配置
3. **版本号不要随意省略**：除非父工程（如 Spring Boot 父工程）已经统一管理了版本
4. **修改 pom.xml 后记得刷新**：IDEA 中点击 Maven 刷新按钮，让新依赖生效

---

## 六、总结

| 知识点 | 核心内容 |
|--------|----------|
| 坐标 | 资源（jar）的唯一标识，可唯一定位资源位置 |
| 三要素 | groupId（组织，域名反写）、artifactId（项目名）、version（版本号） |
| 引入依赖 | 在 pom.xml 的 `<dependencies>` 中配置 `<dependency>` |
| 传递依赖 | A 依赖 B、B 依赖 C，则 A 自动获得 C |

---

> 关联知识点：[Maven 入门](01-Maven入门.md) | [Maven 依赖范围与常见问题](03-Maven依赖范围与常见问题.md)

---

**上一张**：[← Maven 入门](01-Maven入门.md) | **下一张**：[Maven 依赖范围与常见问题 →](03-Maven依赖范围与常见问题.md)
