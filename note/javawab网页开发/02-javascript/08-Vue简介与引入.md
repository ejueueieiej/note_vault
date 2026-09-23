# Vue 简介与引入

> 一句话概括：Vue 是渐进式的 JS 框架，用于构建用户界面；通过模块方式引入后，创建应用实例并挂载到 DOM 元素上，用 data() 准备数据、用插值表达式渲染页面

---

## 一、Vue 是什么

**Vue：渐进式的 JS 框架，用于构建用户界面。**

| 关键词 | 含义 |
|--------|------|
| 渐进式 | 可以只用它的一部分功能（比如只做数据渲染），也可以配合全家桶搭建大型应用，用多少学多少 |
| JS 框架 | 基于 JS 的成套解决方案，帮我们省去大量手动操作 DOM 的代码 |
| 构建用户界面 | 核心工作：把数据"渲染"到页面上、并响应数据变化 |

回忆一下：原生 JS 里我们要 `querySelector` 拿元素、再手动 `textContent` 改内容。数据一变就要手动同步页面——Vue 帮你自动做这件事。

---

## 二、使用前准备：引入 Vue 模块

```html
<script type="module">
    import { createApp } from "https://unpkg.com/vue@3/dist/vue.esm-browser.js";
</script>
```

> 说明：从 Vue 的线上模块地址引入 ES 模块化的 Vue。因为用的是 `import`，script 标签同样需要 `type="module"`（和上一张模块化笔记的要求一致）。

---

## 三、创建 Vue 程序的应用实例

**完整结构**：

```html
<script type="module">
    import { createApp } from "https://unpkg.com/vue@3/dist/vue.esm-browser.js";

    createApp({
        data() {                    // ← 使用 data() 来返回数据
            return {
                message: "你好，Vue！"
            };
        }
    }).mount("#app");               // ← 挂载到 dom 元素
</script>
```

**分步解析**：

| 步骤 | 代码 | 作用 |
|------|------|------|
| ① 引入 | `import { createApp } from ...` | 拿到创建应用的方法 |
| ② 创建实例 | `createApp({ ... })` | 创建 Vue 程序的应用实例 |
| ③ 准备数据 | `data() { return { ... } }` | 用 data() 返回数据 |
| ④ 挂载 | `.mount("#app")` | 挂载到 dom 元素上 |

> **`mount("#app")` 的含义**：Vue 应用只接管 `id="app"` 这个元素内部的内容，页面上这个元素之外的部分不受影响。

---

## 四、插值表达式渲染页面

使用 `data()` 准备好数据后，通过**插值表达式**渲染页面：

```html
<div id="app">
    <h1>{{ message }}</h1>
    <p>{{ 1 + 2 }}</p>
</div>
```

**插值表达式**：`{{ 变量或表达式 }}` 写在 HTML 中，Vue 会把它替换成对应的**数据值**。

| 写法 | 渲染结果 |
|------|---------|
| `{{ message }}` | 你好，Vue！ |
| `{{ 1 + 2 }}` | 3（支持表达式运算） |

---

## 五、完整可运行示例

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Vue 入门示例</title>
</head>
<body>
    <div id="app">
        <h1>{{ title }}</h1>
        <p>作者：{{ author }}</p>
        <p>今年第 {{ 3 + 4 }} 期</p>
    </div>

    <script type="module">
        import { createApp } from "https://unpkg.com/vue@3/dist/vue.esm-browser.js";

        createApp({
            data() {
                return {
                    title: "鱼鱼周报",
                    author: "深海大肥鱼"
                };
            }
        }).mount("#app");
    </script>
</body>
</html>
```

**渲染结果**：

```
鱼鱼周报
作者：深海大肥鱼
今年第 7 期
```

**关键理解**：

```
data() 中的数据                 页面上的插值表达式
┌──────────────────┐           ┌──────────────────┐
│ title: "鱼鱼周报" │ ────────> │ {{ title }}      │ → 鱼鱼周报
│ author: "深海..." │ ────────> │ {{ author }}     │ → 深海大肥鱼
└──────────────────┘           └──────────────────┘
       数据变了，页面自动更新（响应式）
```

---

## 六、注意事项

1. **引入地址要用模块化版本**：`vue.esm-browser.js` 才能配合 `import` 使用
2. **`type="module"` 不能漏**：否则 import 报错
3. **`{{ }}` 只能写在被挂载的元素内部**：`#app` 外面的插值表达式不会被 Vue 处理，会原样显示
4. **data 必须是函数并返回对象**：`data() { return { ... } }`，直接写对象会报错
5. **挂载选择器要和 HTML 里的 id 对应**：`mount("#app")` 对应 `<div id="app">`

---

## 七、总结

| 知识点 | 核心内容 |
|--------|---------|
| Vue | 渐进式的 JS 框架，用于构建用户界面 |
| 引入 | `import { createApp } from "vue 模块地址"` |
| 创建实例 | `createApp({ ... })` |
| 准备数据 | `data() { return { ... } }` |
| 挂载 | `.mount("#app")` |
| 渲染 | 插值表达式 `{{ 数据 }}` 渲染页面 |

---

> 关联知识点：[Vue 常用指令](09-Vue常用指令.md) | [JS 模块化](07-JS模块化.md)

---

**上一张**：[← JS 模块化](07-JS模块化.md) | **下一张**：[Vue 常用指令 →](09-Vue常用指令.md)
