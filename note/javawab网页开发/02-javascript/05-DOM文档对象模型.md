# DOM 文档对象模型

> 一句话概括：DOM 把 markdown 语言的各个组成部分封装成对象，JS 通过 DOM 对 html 进行操作，核心思想是"把所有元素当作对象来处理"

---

## 一、什么是 DOM

**DOM（Document Object Model，文档对象模型）**：将标记语言的各个组成部分封装成多个对象。

JS 可以通过 DOM 对 html 进行操作——**DOM 操作核心思想：把所有元素当作对象来处理**。

---

## 二、DOM 的对象家族

```
document（文档对象）
    │
    └── document（根元素）
            ├── element<head>
            └── element<body>
                    ├── element<p>
                    │     └── text（文本对象）
                    ├── attribute（属性对象）
                    └── comment（注释对象）
```

| 对象 | 名称 | 代表什么 |
|------|------|---------|
| `document` | 文档对象 | 整个网页文档 |
| `element` | 元素对象 | 一个个标签，如 `<body>`、`<p>` |
| `attribute` | 属性对象 | 标签的属性，如 class、id |
| `text` | 文本对象 | 标签里的文字内容 |
| `comment` | 注释对象 | HTML 注释 |

---

## 三、获取 DOM 元素

根据 **CSS 选择器**来获取 DOM 元素：

| 方法 | 作用 | 返回 |
|------|------|------|
| `document.querySelector('选择器')` | 获取**匹配的第一个**元素 | 一个元素对象 |
| `document.querySelectorAll('选择器')` | 获取**匹配到的所有**元素 | NodeList 节点集合 |

```html
<p class="info">第一条</p>
<p class="info">第二条</p>
<p class="info">第三条</p>

<script>
    // 只拿第一个
    let first = document.querySelector('.info');
    console.log(first.textContent);        // 第一条

    // 拿到全部
    let all = document.querySelectorAll('.info');
    console.log(all.length);               // 3
    console.log(all[1].textContent);       // 第二条（用索引访问）
</script>
```

> **注意**：`querySelectorAll()` 得到的是 **NodeList 节点集合**，是一个**伪数组**——有长度、有索引，但**没有数组的操作方法**（如 push、map 等不能直接用）。

### 3.1 选择器写法速查

| 选择器 | 写法 | 示例 |
|--------|------|------|
| 标签选择器 | 标签名 | `querySelector('div')` |
| 类选择器 | `.类名` | `querySelector('.info')` |
| ID 选择器 | `#id名` | `querySelector('#header')` |
| 后代选择器 | 空格分隔 | `querySelector('ul li')` |

---

## 四、操作元素

拿到元素对象后，就可以像操作对象一样改它的属性和内容：

### 4.1 改内容

```javascript
let title = document.querySelector('h1');

title.textContent = "新标题";      // 修改文本内容
title.innerHTML = "<em>新标题</em>"; // 修改内容（可解析 HTML 标签）
```

| 属性 | 说明 |
|------|------|
| `textContent` | 纯文本，标签会被当普通文字显示 |
| `innerHTML` | 可解析 HTML 标签，能插入新元素 |

### 4.2 改属性

```javascript
let img = document.querySelector('img');

img.src = "images/new-poster.png";   // 修改 src 属性
img.alt = "新封面";                   // 修改 alt 属性
```

### 4.3 改样式

```javascript
let box = document.querySelector('.box');

box.style.backgroundColor = "lightblue";   // 单个样式
box.style.fontSize = "20px";
```

> CSS 属性名中的 `-` 要换成小驼峰：`background-color` → `backgroundColor`。

---

## 五、完整示例：切换图片

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>DOM 操作示例</title>
</head>
<body>
    <img class="poster" src="images/fish-1.png" alt="鱼鱼照片">
    <p class="desc">当前展示：鱼鱼第一天上班</p>

    <script>
        let img = document.querySelector('.poster');
        let desc = document.querySelector('.desc');

        // 通过 DOM 修改元素
        img.src = "images/fish-2.png";
        desc.textContent = "当前展示：鱼鱼第二天上班";
    </script>
</body>
</html>
```

**效果**：页面加载后，图片和描述文字都被 JS 替换为新内容。

**执行过程**：

```
① querySelector('.poster') → 拿到 <img> 元素对象
② img.src = "..."          → 修改 src 属性 → 浏览器自动加载新图
③ desc.textContent = "..." → 修改文本内容
```

---

## 六、注意事项

1. **脚本要放在元素之后**：JS 执行到 `querySelector` 时，对应的 HTML 必须已经解析完毕（所以 `<script>` 放 body 底部），否则拿到的是 `null`
2. **NodeList 是伪数组**：有 length 和索引，但不能用 push 等数组方法；需要遍历时用 `for` 循环或 `forEach`
3. **`textContent` 与 `innerHTML` 的区别**：前者安全（不解析标签），后者能插入 HTML，但插入用户输入的内容有 XSS 风险
4. **选择器写法与 CSS 一致**：`querySelector` 里写的就是 CSS 选择器字符串

---

## 七、总结

| 知识点 | 核心内容 |
|--------|---------|
| DOM | 文档对象模型，将标记语言各部分封装成对象 |
| 核心思想 | 把所有元素当作对象来处理 |
| 获取元素 | `querySelector('选择器')` 拿第一个；`querySelectorAll('选择器')` 拿全部 |
| NodeList | 伪数组：有长度、有索引，无数组操作方法 |
| 修改内容 | `textContent` / `innerHTML` |
| 修改属性 | `元素.属性 = 新值`，如 `img.src` |
| 修改样式 | `元素.style.backgroundColor = "..."` |

---

> 关联知识点：[对象与 JSON](04-对象与JSON.md) | [事件监听](06-事件监听.md)

---

**上一张**：[← 对象与 JSON](04-对象与JSON.md) | **下一张**：[事件监听 →](06-事件监听.md)
