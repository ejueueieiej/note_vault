# Java Stream 流

> 一句话概括：流是一串可逐个处理的数据，通过中间操作（map/filter）链式加工、终止操作（collect）收回结果；处理文本数据时非常好用

---

## 一、为什么需要 Stream

处理文本数据时经常遇到"对一批数据做筛选、转换、再收集"的需求——比如拿到一份微信导出的 `.txt` 聊天记录，想筛选出包含某个关键词的所有行。传统写法要写循环 + 判断 + 往新集合里塞数据，代码又长又杂。

**Stream 流**就是为此而生的数据处理方式。

---

## 二、什么是流

**流是：一串可逐个处理的数据。**

**如何得到流**：通过 `.stream()` 把集合等容器转为流。

```java
List<String> lines = List.of("张三: 你好", "李四: 在忙", "张三: 一起吃饭吗");

lines.stream();   // 把 List 容器 转为 流
```

---

## 三、两类操作

| 操作类型 | 特点 | 代表方法 |
|----------|------|---------|
| ① 中间操作 | 返回的还是流，可以**链式操作**继续处理 | `map`、`filter` |
| ② 终止操作 | **消费流**，产生最终结果 | `collect` |

**链式结构示意**：

```
stream() ──▶ map（中间操作）──▶ filter（中间操作）──▶ collect（终止操作）──▶ 结果
    变为流        返回流              返回流                产出最终结果
```

**记忆要点**：中间操作可以串任意多个，最后必须用终止操作"收尾"，否则整个流不会执行。

---

## 四、三个核心方法

### 4.1 map —— 一一转换

**map：一一转换，进多少出多少。**

```java
stream.map(处理函数)
```

- 流里有多少个元素，转换后还是多少个元素
- 每个元素依次经过"处理函数"变成新元素

### 4.2 filter —— 筛选

**filter：筛选，留下满足条件的元素。**

```java
stream.filter(处理函数)
```

- 处理函数返回 `true` 的元素留下，返回 `false` 的丢弃
- 元素个数可能变少，元素本身不改变

### 4.3 collect —— 收回结果

**collect：把流收回容器，是终止操作。**

- **Collectors 是其工具类**，告诉 collect 要如何操作
- 例：`.collect(Collectors.toList())` 收回列表

```java
.collect(Collectors.toList())   // 把流中的元素收集进一个 List
```

---

## 五、综合示例：处理微信聊天记录

**示例数据**（`wechat.txt` 中的几行）：

| 行号 | 内容 |
|------|------|
| 1 | 张三: 中午一起吃饭吗 |
| 2 | 李四: 今天不行，要开会 |
| 3 | 张三: 那明天中午呢 |
| 4 | 李四: 明天可以，去哪吃 |

需求：筛选出所有提到"中午"的聊天记录。

```java
List<String> lines = Files.readAllLines(Path.of("wechat.txt"));
List<String> result = lines.stream()
        .map(String::trim)                      // 中间操作：去掉每行首尾空格
        .filter(line -> line.contains("中午"))   // 中间操作：只留包含"中午"的行
        .collect(Collectors.toList());          // 终止操作：收回列表

System.out.println(result.size());
```

**执行结果**：

| stage | 结果 |
|-------|------|
| map 后 | 4 行（依然是 4 行，一一转换） |
| filter 后 | 2 行（第 1、3 行） |
| collect 后 | `["张三: 中午一起吃饭吗", "张三: 那明天中午呢"]`，`size()` 输出 2 |

**这就是 Stream 处理文本数据的典型套路**：读入文本 → map 清洗 → filter 筛选 → collect 收集。

---

## 六、注意事项

1. **流只能用一次**：流被终止操作消费后就不能再用了，想再处理一遍要重新 `stream()`
2. **map 与 filter 别混淆**：map 是"转换元素"（进多少出多少），filter 是"筛选元素"（数量可能变少）
3. **别忘了终止操作**：只写中间操作不写 collect 等终止操作，流不会真正执行
4. **collect 时用 Collectors 指定收集方式**：`Collectors.toList()` 收集为列表，也可收集为其他容器形式

---

## 七、总结

| 知识点 | 核心内容 |
|--------|----------|
| 流 | 一串可逐个处理的数据，集合可通过 `.stream()` 转为流 |
| 中间操作 | 返回的还是流，可链式继续处理（map、filter） |
| 终止操作 | 消费流产出最终结果（collect） |
| map | 一一转换，进多少出多少 |
| filter | 筛选，留下满足条件的元素 |
| collect | 把流收回容器；Collectors 是告诉它"怎么收"的工具类 |

---

> 关联知识点：[lombok](07-lombok.md) | [三层架构与 @RestController](09-三层架构与RestController.md)

---

**上一张**：[← lombok](07-lombok.md) | **下一张**：[三层架构与 @RestController →](09-三层架构与RestController.md)
