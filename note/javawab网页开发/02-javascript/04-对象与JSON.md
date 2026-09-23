# 对象与 JSON

> 一句话概括：对象是一组"属性名: 属性值"的集合，用于描述一个事物；JSON 是 JS 对象标记法，结构简单、层次分明，常用于数据载体和前后端数据传输

---

## 一、自定义对象

对象用来描述一个**具体事物**，把它的多个特征打包在一起：

```javascript
let person = {
    属性名1: 属性值,
    属性名2: 属性值,
    属性名3: 属性值,
    方法名: function() {
        // 函数体
    }
};
```

**示例**：描述一条用户信息

```javascript
let user = {
    name: "鱼鱼",
    age: 3,
    hobby: "摸鱼",
    sayHi: function() {
        console.log("大家好，我是" + this.name);
    }
};
```

| 部分 | 说明 |
|------|------|
| 属性名 | 描述特征的名字，如 name、age |
| 属性值 | 特征的具体内容，如 "鱼鱼"、3 |
| 方法 | 值是函数的属性，如 sayHi |
| `this` | 在方法中指向当前对象（`this.name` 就是 user.name） |

### 1.1 定义方法的简写

ES6 之后，对象中的 `function` 关键字**可以省略**：

```javascript
let user = {
    name: "鱼鱼",
    // 完整写法
    sayHi: function() {
        console.log("我是" + this.name);
    },
    // 简写（效果完全一样）
    sayHello() {
        console.log("你好呀");
    }
};
```

### 1.2 访问对象成员

```javascript
console.log(user.name);      // 鱼鱼（点语法，最常用）
console.log(user["age"]);    // 3（方括号语法，属性名可放变量）
user.sayHi();                // 调用方法
```

> 注意：访问**属性**不加括号，调用**方法**必须加括号。`user.sayHi` 是函数本身，`user.sayHi()` 才是执行它。

---

## 二、JSON：JS 对象标记法

**JSON（JavaScript Object Notation）** 是 JS 对象标记法。由于其结构简单、层次结构分明，现多用于作为**数据载体**（前后端传输数据、配置文件等）。

### 2.1 JSON 格式的两条规则

1. 通过 `key: value` 键值对形式连接
2. **所有的 key 必须包裹在双引号 `""` 内**

```json
{
    "name": "鱼鱼",
    "age": 3,
    "skills": ["HTML", "CSS", "JS"]
}
```

| 规则 | JS 对象 | JSON |
|------|---------|------|
| key 的引号 | 可加可不加 | **必须加双引号** |
| value 的类型 | 任意 | 字符串、数字、布尔、null、数组、嵌套对象 |
| 能不能写函数 | 能 | **不能**（JSON 只存数据） |

### 2.2 两个核心方法

| 方法 | 作用 | 方向 |
|------|------|------|
| `JSON.stringify()` | 将 JS 对象**序列化为 JSON 文本** | 对象 → 字符串 |
| `JSON.parse()` | 将 JSON 文本**转化为 JS 对象** | 字符串 → 对象 |

```javascript
let user = { name: "鱼鱼", age: 3 };

// 对象 → 字符串（发给服务器时）
let jsonText = JSON.stringify(user);
console.log(jsonText);            // {"name":"鱼鱼","age":3}
console.log(typeof jsonText);     // string

// 字符串 → 对象（接收服务器数据后）
let obj = JSON.parse(jsonText);
console.log(obj.name);            // 鱼鱼
console.log(typeof obj);          // object
```

**典型使用场景**（前后端交互）：

```
浏览器                          服务器
  │                              │
  │ ① 对象 → JSON.stringify → 字符串
  │ ──────────────────────────────>│
  │                              │
  │ ② 字符串 ← JSON.parse ← JSON 文本
  │ <──────────────────────────────│
```

---

## 三、注意事项

1. **JSON 的 key 必须加双引号**：这是 JSON 与 JS 对象最大的格式差异，也是手写 JSON 最常犯的错
2. **JSON 不能包含函数**：`{"fn": function(){}}` 不是合法 JSON
3. **JSON 不能写注释**：标准 JSON 不支持 `//` 注释
4. **`JSON.parse()` 的参数必须是合法 JSON 字符串**：格式不对会直接抛错
5. **属性名区分大小写**：`user.name` 和 `user.Name` 是两个不同的属性

---

## 四、总结

| 知识点 | 核心内容 |
|--------|---------|
| 对象定义 | `let 对象名 = { 属性名: 属性值, ... }` |
| 对象方法 | 值是函数的属性，`function` 关键字可省略 |
| 访问成员 | `对象.属性` / `对象["属性"]` / `对象.方法()` |
| JSON 概念 | JS 对象标记法，结构简单、层次分明，常用于数据载体 |
| JSON 格式 | `key: value`，**所有 key 必须加双引号** |
| 核心方法 | `JSON.stringify()` 对象转文本；`JSON.parse()` 文本转对象 |

---

> 关联知识点：[函数](03-函数.md) | [DOM 文档对象模型](05-DOM文档对象模型.md)

---

**上一张**：[← 函数](03-函数.md) | **下一张**：[DOM 文档对象模型 →](05-DOM文档对象模型.md)
