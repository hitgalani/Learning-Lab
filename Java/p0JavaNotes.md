# JAVA RUN STEPS

## STEP 1: SET JAVA JDK PATH

```bat
set "PATH=\\192.168.10.223\25bca577\COPY\Java\Java\jdk1.7.0_80\bin;%PATH%"
```

## STEP 2: COMPILE JAVA FILE

Use the `javac` compiler to compile your Java file.

> **IMPORTANT:** The Java filename and the `public class` name must be the exact same.

**Example:**
```bat
javac p1.java
```

## STEP 3: RUN JAVA FILE

Use the Java class name to run the program.

**Example:**
```bat
java p1
```

---

### IMPORTANT RULES

1. First, compile the Java file using `javac`.
2. If compilation is successful, run the program using `java`.
3. Use only the class name when running Java.
4. Do not use `.java` or `.class` extensions in the run command.
5. The Java filename and `public class` name must match.
6. Your Java class must contain a valid `main()` method.

---

### COMPLETE EXAMPLE

```bat
set "PATH=\\192.168.10.223\25bca577\COPY\Java\Java\jdk1.7.0_80\bin;%PATH%"
javac p1.java
java p1
```

---

### JAVA FILE AND CLASS NAME EXAMPLES

| File Name | Public Class Name | Run Command |
| :--- | :--- | :--- |
| `p1.java` | `public class p1` | `java p1` |
| `p2.java` | `public class p2` | `java p2` |
| `p3.java` | `public class p3` | `java p3` |
| `p4.java` | `public class p4` | `java p4` |
| `p5.java` | `public class p5` | `java p5` |

---

### FINAL NOTE

* Always **compile first** and **run second**.
* Use the matching Java class name to execute your program.
