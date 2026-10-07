# Vue 生命周期

> 一句话概括：Vue 生命周期指一个 Vue 对象从创建到销毁的过程，分为八个阶段，每个阶段会触发一个自动执行的钩子函数（勾子方法），钩子与 data() 同级

---

## 一、什么是生命周期

**生命周期：指一个对象从创建到销毁的过程。**

Vue 实例从"创建"到"销毁"会经历一系列阶段，每个阶段 Vue 都会自动做不同的准备工作。为了让开发者能在这些时机"插手"做自己的事，Vue 提供了对应的方法。

**生命周期的八个阶段：每触发一个生命周期事件，会自动执行一个生命周期方法（钩子）。**

| 名称 | 说明 |
|------|------|
| 生命周期方法 | 官方叫法 |
| **钩子方法** | 通俗叫法——像钩子一样"挂"在生命周期的各个节点上，到了时机自动被调用 |

---

## 二、八个钩子函数

| 阶段 | 钩子函数 | 触发时机 |
|------|---------|---------|
| 创建 | `beforeCreate` | 创建前 |
| 创建 | `created` | 创建后 |
| 载入 | `beforeMount` | 载入前 |
| 载入 | `mounted` | 载入完成 |
| 更新 | `beforeUpdate` | 数据更新前 |
| 更新 | `updated` | 更新后 |
| 销毁 | `beforeUnmount` | 组件销毁前 |
| 销毁 | `unmounted` | 销毁后 |

### 2.1 按阶段分组记忆

```
创建阶段                 载入阶段                 更新阶段              销毁阶段
┌───────────────┐       ┌───────────────┐       ┌─────────────┐      ┌──────────────┐
│ beforeCreate  │       │ beforeMount   │       │ beforeUpdate│      │ beforeUnmount│
│ created       │       │ mounted       │       │ updated     │      │ unmounted    │
└───────────────┘       └───────────────┘       └─────────────┘      └──────────────┘
   "创建前/后"             "载入前/完成"            "数据更新前/后"        "销毁前/后"
```

**记忆技巧**：每个阶段都是一对"before... / 完成态"。注意有两处命名不同——载入完成是 `mounted`（不是 mounted... 就叫这个）、销毁前的钩子叫 `beforeUnmount`。

### 2.2 两条重要规则

- **钩子方法会自动调用，但仍需手动声明**：Vue 负责在正确时机调用，但代码要你自己写进去
- **钩子方法与 `data()` 同级**：写在 createApp 的配置对象里，和 data()、methods 平级

```javascript
createApp({
    data() {
        return { ... };
    },
    methods: {
        ...
    },
    // 钩子函数与 data() 同级
    created() {
        console.log("创建后，数据已准备");
    },
    mounted() {
        console.log("载入完成，页面已经渲染好了");
    }
}).mount("#app");
```

---

## 三、完整示例：观察生命周期执行顺序

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Vue 生命周期示例</title>
</head>
<body>
    <div id="app">
        <p>{{ message }}</p>
        <button @click="message = '数据更新啦'">更新数据</button>
    </div>

    <script type="module">
        import { createApp } from "https://unpkg.com/vue@3/dist/vue.esm-browser.js";

        createApp({
            data() {
                return { message: "初始内容" };
            },
            created() {
                console.log("① created：创建后");
            },
            beforeMount() {
                console.log("② beforeMount：载入前");
            },
            mounted() {
                console.log("③ mounted：载入完成");
            },
            beforeUpdate() {
                console.log("④ beforeUpdate：数据更新前");
            },
            updated() {
                console.log("⑤ updated：更新后");
            }
        }).mount("#app");
    </script>
</body>
</html>
```

**控制台输出顺序**：

| 操作 | 控制台输出 |
|------|-----------|
| 页面加载 | ① created → ② beforeMount → ③ mounted |
| 点击"更新数据"按钮 | ④ beforeUpdate → ⑤ updated |

> 销毁钩子在上面的例子里不会打印——因为页面一直在使用中，实例没有销毁。当组件被切换移除时，才会触发 `beforeUnmount` → `unmounted`。

---

## 四、实际用途

| 钩子 | 常见用途 |
|------|---------|
| `created` | 数据初始化（如：拿到 data 后加工初始数据） |
| `mounted` | **最常用**——页面载入完成后发送 Axios 请求，加载列表数据 |
| `updated` | 数据更新后需要做的额外同步 |
| `unmounted` | 清理定时器等资源 |

**学习提示（Java 工程师视角）**：作为 Java 工程师，Vue 生命周期重点掌握 `mounted` 即可——它覆盖了"页面载入完成后发请求加载数据"这一最主要的使用场景。

**典型场景**：列表页打开时自动加载数据——就写在 `mounted` 里：

```javascript
async mounted() {
    let result = await axios({
        method: 'GET',
        url: "/api/products"
    });
    this.products = result.data;
}
```

---

## 五、注意事项

1. **钩子函数写在配置对象中，与 `data()` 同级**：不要写进 methods 里面
2. **钩子函数不需要手动调用**：Vue 在对应时机自动调用，手动声明、自动执行
3. **发送请求一般放 `mounted`**：此时 DOM 已渲染完成，能确保拿到的数据可以正常渲染到页面上
4. **`beforeUnmount` / `unmounted` 注意拼写**：Vue 3 中用的是 "unmount" 系列命名

---

## 六、总结

| 知识点 | 核心内容 |
|--------|---------|
| 生命周期 | 一个 Vue 对象从创建到销毁的过程 |
| 八个阶段 | 创建（beforeCreate/created）、载入（beforeMount/mounted）、更新（beforeUpdate/updated）、销毁（beforeUnmount/unmounted） |
| 钩子方法 | 每个阶段自动执行的方法（勾子），需手动声明 |
| 位置 | 与 `data()` 同级 |
| 常用 | `mounted` 中发 Axios 请求加载数据 |

---

> 关联知识点：[Ajax 与 Axios](10-Ajax与Axios.md) | [Vue 简介与引入](08-Vue简介与引入.md)

---

**上一张**：[← Ajax 与 Axios](10-Ajax与Axios.md) | **下一张**：无
