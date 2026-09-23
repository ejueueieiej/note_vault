# Ajax 与 Axios

> 一句话概括：Ajax 让页面在不重新加载的情况下与服务器交换数据、更新部分网页；Axios 是对原生 Ajax 进行了封装，用更简洁的写法发送 HTTP 请求

---

## 一、Ajax 是什么

**Ajax（Asynchronous JavaScript and XML，异步 JS 和 XML）**。

> XML 是一种标记语言，可以用来存储复杂的数据结构（了解即可——如今实际开发中，数据大多用 JSON 传输）。

### 1.1 两大作用

| 作用 | 说明 |
|------|------|
| ① 发送请求并获取响应 | 通过 Ajax 可以给服务器发送请求，并获取服务器响应的数据 |
| ② 异步交互 | 在不重新加载整个页面的情况下，可以与服务器交换数据并更新部分网页 |

**"异步"的直观感受**：

```
传统方式：点"下一页" → 整页刷新（白屏、重新加载所有内容）
Ajax 方式：点"下一页" → 只更新列表区域，页面其他部分纹丝不动
```

---

## 二、Axios：原生 Ajax 的封装

**Axios：对原生 Ajax 进行了封装**，用起来更简洁。

### 2.1 使用步骤

1. 引入 Axios 的 js 文件
2. 使用 Axios 发送请求

### 2.2 基本语法

```javascript
axios({
    method: 'GET',          // ← 请求方式：GET / POST
    url: "请求地址"          // ← 请求地址
})
.then((result) => {         // ← 成功回调函数
    console.log(result.data);
})
.catch((err) => {           // ← 失败回调函数
    alert(err);
});
```

| 部分 | 说明 |
|------|------|
| `method` | 请求方式，`'GET'` 或 `'POST'` |
| `url` | 请求地址 |
| `.then(成功回调)` | 请求成功后执行，`result.data` 是服务器返回的数据 |
| `.catch(失败回调)` | 请求失败后执行，处理错误 |

### 2.3 GET 与 POST 的参数传法

| 参数 | 用途 | 对应请求方式 |
|------|------|-------------|
| `data` | 请求数据（放在请求体中） | **POST** |
| `params` | 发送请求时携带的 url 参数 | **GET** |

```javascript
// POST 请求：提交的数据放在 data
axios({
    method: 'POST',
    url: "/api/login",
    data: {
        username: "鱼鱼",
        password: "123456"
    }
}).then(result => console.log(result.data));

// GET 请求：携带的参数放在 params
axios({
    method: 'GET',
    url: "/api/search",
    params: {
        keyword: "白饭"
    }
}).then(result => console.log(result.data));
```

---

## 三、async / await：把异步变"同步写法"

**在方法前加 `async` 和 `await` 前缀，可让方法中 Axios 的异步请求变为同步**（从阅读和书写的角度，代码像同步一样顺序执行）：

```javascript
async function loadData() {
    let result = await axios({
        method: 'GET',
        url: "/api/products"
    });

    console.log(result.data);   // 拿到数据后继续往下执行
}
```

**对比体验**：

```javascript
// 回调写法：嵌套在 then 里
axios({ method: 'GET', url: "/api/products" })
    .then(result => { console.log(result.data); });

// async/await 写法：顺序执行，更像普通代码
async function loadData() {
    let result = await axios({ method: 'GET', url: "/api/products" });
    console.log(result.data);
}
```

> `await` 会"等"请求完成后再执行下一行。注意 `await` 只能用在 `async` 修饰的函数里。

---

## 四、完整示例：查询商品列表

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Axios 请求示例</title>
</head>
<body>
    <button class="btn">加载商品</button>
    <ul class="list"></ul>

    <script src="https://unpkg.com/axios/dist/axios.min.js"></script>
    <script>
        let btn = document.querySelector('.btn');
        let list = document.querySelector('.list');

        btn.addEventListener('click', async function() {
            try {
                let result = await axios({
                    method: 'GET',
                    url: "/api/products",
                    params: { page: 1 }
                });

                // 把返回的数据渲染到页面
                let html = "";
                result.data.forEach(item => {
                    html += `<li>${item.name} —— ${item.price} 元</li>`;
                });
                list.innerHTML = html;
            } catch (err) {
                alert("加载失败：" + err);
            }
        });
    </script>
</body>
</html>
```

**交互过程**：

| 步骤 | 发生了什么 |
|------|-----------|
| ① 点击按钮 | 触发 click 事件 |
| ② 发送请求 | Axios 向 /api/products 发送 GET 请求 |
| ③ 等待响应 | `await` 等服务器返回数据 |
| ④ 渲染页面 | 用返回数据拼接 HTML，更新列表区域（页面不刷新） |

---

## 五、注意事项

1. **`.then` 和 `.catch` 要成对考虑**：成功回调处理数据，失败回调处理异常，别只写一半
2. **GET 用 params，POST 用 data**：传参位置弄反，服务器就收不到数据
3. **`await` 必须在 `async` 函数内**：普通函数里用 `await` 会直接报错
4. **先引入 axios 再使用**：`<script src="axios.min.js"></script>` 要在自己的脚本之前
5. **result.data 才是数据**：返回的 `result` 是完整响应对象，业务数据在 `result.data` 里

---

## 六、总结

| 知识点 | 核心内容 |
|--------|---------|
| Ajax | 异步 JS 和 XML；发请求、收数据，不刷新页面更新局部内容 |
| Axios | 对原生 Ajax 的封装，语法更简洁 |
| 请求语法 | `axios({ method, url }).then(成功).catch(失败)` |
| 参数 | `data` 传 POST 请求体；`params` 传 GET 的 url 参数 |
| async/await | `async` 修饰函数、`await` 等待异步结果，代码顺序化 |

---

> 关联知识点：[Vue 常用指令](09-Vue常用指令.md) | [Vue 生命周期](11-Vue生命周期.md)

---

**上一张**：[← Vue 常用指令](09-Vue常用指令.md) | **下一张**：[Vue 生命周期 →](11-Vue生命周期.md)
