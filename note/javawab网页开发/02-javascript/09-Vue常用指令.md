# Vue 常用指令

> 一句话概括：Vue 指令是写在标签上的特殊属性，v-for 遍历渲染、v-bind 绑定属性、v-if/v-show 条件渲染、v-model 双向绑定、v-on 绑定事件

---

## 一、指令速查

| 指令 | 作用 |
|------|------|
| `v-for` | 列表渲染，遍历容器元素或对象属性 |
| `v-bind` | 为 html 标签绑定属性值 |
| `v-if` / `v-else` | 条件性渲染元素 |
| `v-show` | 根据条件来显示元素 |
| `v-model` | 用在表单上，创建双向数据绑定 |
| `v-on` | 为 html 元素绑定事件 |

---

## 二、v-for：列表渲染

**语法**：

```html
<tr v-for="(item, index) in items" :key="item.id">
    {{ item }} 
</tr>
```

| 部分 | 说明 |
|------|------|
| `items` | 表示要遍历的数组 |
| `item` | 遍历出来的元素 |
| `index` | 索引，**可省略** |
| `:key` | 给每项一个唯一标识，帮助 Vue 高效更新 |

**注意**：遍历的数组必须在 `data` 内定义。

**想让哪个标签显示多次，就把 v-for 写在那个标签上。**

### 2.1 完整示例：商品列表

```html
<div id="app">
    <ul>
        <li v-for="(item, index) in products" :key="item.id">
            {{ index + 1 }}. {{ item.name }} —— {{ item.price }} 元
        </li>
    </ul>
</div>

<script type="module">
    import { createApp } from "https://unpkg.com/vue@3/dist/vue.esm-browser.js";

    createApp({
        data() {
            return {
                products: [
                    { id: 101, name: "白饭", price: 3 },
                    { id: 102, name: "鱼罐头", price: 12 },
                    { id: 103, name: "鱼片", price: 25 }
                ]
            };
        }
    }).mount("#app");
</script>
```

**渲染结果**：

```
1. 白饭 —— 3 元
2. 鱼罐头 —— 12 元
3. 鱼片 —— 25 元
```

---

## 三、v-bind：绑定属性

**作用**：为标签属性**动态绑定值**。

```html
<img v-bind:src="imgUrl">
```

> 注意：插值表达式写法**不能出现在标签内部**（比如 `<img src="{{ imgUrl }}">` 是错的），标签属性要用 `v-bind`。

| 写法 | 说明 |
|------|------|
| `v-bind:src="imgUrl"` | 完整写法 |
| `:src="imgUrl"` | 简写（去掉 v-bind，只留冒号），**更常用** |

```html
<div id="app">
    <img :src="imgUrl" :alt="imgAlt" width="200">
</div>

<script type="module">
    import { createApp } from "https://unpkg.com/vue@3/dist/vue.esm-browser.js";

    createApp({
        data() {
            return {
                imgUrl: "images/fish.png",
                imgAlt: "鱼鱼照片"
            };
        }
    }).mount("#app");
</script>
```

---

## 四、v-if / v-else：条件渲染

根据条件决定**要不要渲染**这个元素：

```html
<div id="app">
    <p v-if="score >= 60">及格了！</p>
    <p v-else>下次加油</p>
</div>
```

| 条件 | 渲染结果 |
|------|---------|
| `score` 为 75 | 显示"及格了！" |
| `score` 为 45 | 显示"下次加油" |

## 五、v-show：根据条件显示

```html
<p v-show="isVisible">这段文字可以显示/隐藏</p>
```

### 5.1 v-if 与 v-show 的区别

| 对比维度 | `v-if` | `v-show` |
|---------|--------|----------|
| 实现方式 | 条件为假时**销毁**元素，为真时**重建** | 元素始终存在，用 CSS 的 `display: none` 隐藏 |
| 切换开销 | 高（要增删 DOM） | 低（只改样式） |
| 初始渲染开销 | 假值时什么都不做（低） | 无论真假都要先渲染（高） |
| 适用场景 | 条件**很少变化** | 条件**频繁切换** |

---

## 六、v-model：双向数据绑定

**用在表单上，创建双向数据绑定**。

> **需要先在 `data()` 内创建数据对象**。

```html
<div id="app">
    <input v-model="keyword" placeholder="输入查询条件">
    <p>查询中：{{ keyword }}</p>
    <button @click="search">搜索</button>
</div>

<script type="module">
    import { createApp } from "https://unpkg.com/vue@3/dist/vue.esm-browser.js";

    createApp({
        data() {
            return {
                keyword: ""
            };
        },
        methods: {
            search() {
                alert("正在搜索：" + this.keyword);
            }
        }
    }).mount("#app");
</script>
```

**用于绑定用户输入的查询条件**等表单场景。

**什么是"双向"**：

```
输入框 ──用户输入──> data.keyword  （视图 → 数据）
data.keyword ──自动更新──> 输入框内容  （数据 → 视图）

两个方向自动同步，不用手动取值赋值
```

---

## 七、v-on：绑定事件

**语法**：

```html
<button v-on:click="方法名">按钮</button>
```

**简写为 `@`**：

```html
<button @click="方法名">按钮</button>
```

| 写法 | 说明 |
|------|------|
| `v-on:click="search"` | 完整写法 |
| `@click="search"` | 简写，**更常用** |

**方法要定义在 methods 中**：

```javascript
createApp({
    data() {
        return { count: 0 };
    },
    methods: {
        addOne() {
            this.count++;
        }
    }
}).mount("#app");
```

```html
<div id="app">
    <button @click="addOne">点我 +1</button>
    <p>当前计数：{{ count }}</p>
</div>
```

**互动过程**：每点一次按钮，`count + 1`，页面上的数字自动更新。

---

## 八、完整示例：待办清单小页面

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Vue 指令综合示例</title>
</head>
<body>
    <div id="app">
        <h2>{{ title }}</h2>
        <input v-model="newTodo" placeholder="输入待办事项" @keyup.enter="addTodo">
        <button @click="addTodo">添加</button>

        <ul>
            <li v-for="(todo, index) in todos" :key="todo.id">
                {{ index + 1 }}. {{ todo.text }}
                <span v-if="todo.done">（已完成）</span>
                <span v-else @click="todo.done = true" style="color: blue; cursor: pointer;">[完成]</span>
            </li>
        </ul>
        <p v-show="todos.length === 0">还没有待办，快去添加吧~</p>
    </div>

    <script type="module">
        import { createApp } from "https://unpkg.com/vue@3/dist/vue.esm-browser.js";

        createApp({
            data() {
                return {
                    title: "鱼鱼待办清单",
                    newTodo: "",
                    todos: [
                        { id: 1, text: "吃白饭", done: true },
                        { id: 2, text: "看鱼片", done: false }
                    ],
                    nextId: 3
                };
            },
            methods: {
                addTodo() {
                    if (this.newTodo.trim() === "") return;
                    this.todos.push({ id: this.nextId++, text: this.newTodo, done: false });
                    this.newTodo = "";
                }
            }
        }).mount("#app");
    </script>
</body>
</html>
```

**指令综合运用**：

| 指令 | 用在哪里 | 作用 |
|------|---------|------|
| `v-model` | 输入框 | 双向绑定 newTodo |
| `@click` / `@keyup.enter` | 按钮 / 输入框 | 添加待办 |
| `v-for` | `<li>` | 遍历 todos 渲染列表 |
| `:key` | `<li>` | 每项的唯一标识 |
| `v-if` / `v-else` | `<span>` | 已完成/未完成状态切换 |
| `v-show` | `<p>` | 列表为空时显示提示 |

---

## 九、注意事项

1. **遍历数组必须在 data 中定义**：v-for 的数据来源不能凭空出现
2. **标签属性用 `v-bind`，不能用插值表达式**：`<img src="{{ url }}">` 是错的
3. **v-for 要配 `:key`**：给 Vue 一个"身份标识"，否则列表更新可能出错，代码也会收到警告
4. **v-model 只能用在表单元素上**：input、select、textarea 等
5. **v-if vs v-show 选对场景**：频繁切换用 `v-show`，条件很少变用 `v-if`
6. **简写别记混**：`:` 是 v-bind 的简写（绑定属性），`@` 是 v-on 的简写（绑定事件）

---

## 十、总结

| 指令 | 核心内容 |
|------|---------|
| `v-for` | 列表渲染：`(item, index) in 数组`，配 `:key` |
| `v-bind` | 绑定属性：`v-bind:src` → 简写 `:src` |
| `v-if` / `v-else` | 条件渲染：为假时销毁元素 |
| `v-show` | 条件显示：用 display:none 隐藏，元素还在 |
| `v-model` | 表单双向绑定：视图与数据自动同步 |
| `v-on` | 绑定事件：`v-on:click` → 简写 `@click` |

---

> 关联知识点：[Vue 简介与引入](08-Vue简介与引入.md) | [Vue 生命周期](11-Vue生命周期.md)

---

**上一张**：[← Vue 简介与引入](08-Vue简介与引入.md) | **下一张**：[Ajax 与 Axios →](10-Ajax与Axios.md)
