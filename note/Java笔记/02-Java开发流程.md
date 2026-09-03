# Java 开发流程

> 一句话概括：从写下第一行代码到程序跑起来，Java 经历"编写 -> 编译 -> 运行"三步，还能打包分发。

---

## 概念定义

Java 是一门**先编译、后解释执行**的语言。你写的源代码（`.java`）不能直接运行，必须先用编译器翻译成字节码（`.class`），再由 JVM 来执行。

---

## 开发流程详解

### 第一步：编写源文件（`.java`）

用文本编辑器或 IDE（如 IntelliJ IDEA、VS Code）编写 Java 代码，保存为 `.java` 文件。

**文件名规则**：文件名必须和类名完全一致（包括大小写）。

```java
// 文件名必须是 Hello.java
public class Hello {
    public static void main(String[] args) {
        System.out.println("Hello, World!");
    }
}
```

---

### 第二步：编译（`.java` -> `.class`）

使用 JDK 中的 `javac` 编译器将源文件编译为字节码文件。

```bash
javac Hello.java
```

编译成功后，同目录下会生成 `Hello.class` 文件。这个文件是二进制的字节码，人读不懂，但 JVM 能执行。

---

### 第三步：运行（使用 `java` 命令）

使用 JDK 中的 `java` 命令启动 JVM 来执行字节码文件。

```bash
java Hello
```

注意：这里**不需要加 `.class` 后缀**，JVM 会自动寻找对应的类。

**输出结果**：

```
Hello, World!
```

---

### 第四步（可选）：打包（`.class` -> `.jar`）

当程序开发完成后，可以使用 `jar` 工具将多个 `.class` 文件打包为一个 `.jar` 归档文件，方便分发和部署。

```bash
jar cf hello.jar Hello.class
```

`.jar` 文件本质上就是一个 ZIP 压缩包，里面装着 `.class` 文件和相关资源。

---

## 完整流程图

```
 编写               编译                运行
.java ──javac──> .class ──java──> 运行结果
                    │
                    └──jar──> .jar 归档文件（可选，用于分发）
```

---

## 实操示例

假设我们要写一个简单的 Java 程序，输出当前日期：

**源文件** `DateDemo.java`：

```java
import java.time.LocalDate;

public class DateDemo {
    public static void main(String[] args) {
        LocalDate today = LocalDate.now();
        System.out.println("今天是：" + today);
    }
}
```

**编译并运行**：

```bash
# 编译
javac DateDemo.java

# 运行
java DateDemo
```

**输出**：

```
今天是：2026-09-03
```

**打包**：

```bash
jar cf DateDemo.jar DateDemo.class
```

---

## 命令速查表

| 命令 | 作用 | 示例 |
|------|------|------|
| `javac` | 编译 `.java` -> `.class` | `javac Hello.java` |
| `java` | 运行 `.class` 文件 | `java Hello` |
| `jar cf` | 打包为 `.jar` 归档文件 | `jar cf app.jar Main.class` |
| `jar xf` | 解包 `.jar` 文件 | `jar xf app.jar` |

---

## 常见误区

| 误区 | 正确理解 |
|------|---------|
| "java Hello.class" | 错误写法。运行时**不加** `.class` 后缀，直接 `java Hello` |
| "javac 不需要 JDK" | 错误。`javac` 是 JDK 的一部分，只装 JRE 无法编译 |
| ".jar 就是可执行程序" | 不完全对。`.jar` 需要配合 JVM 才能运行，不是像 `.exe` 那样直接双击就能跑 |

---

> 关联知识点：[01-JVM/JRE/JDK三大核心概念](01-JVM-JRE-JDK三大核心概念.md)

---

**上一张**：[01-JVM/JRE/JDK三大核心概念](01-JVM-JRE-JDK三大核心概念.md) | **下一张**：无
