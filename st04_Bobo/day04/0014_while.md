# `while`

Повтаря тялото на цикъла, докато дадено условие е вярно.

<pre style="color-scheme: light dark;
    --keyword-color: light-dark(#1d4ed8, #f74a4a);
    --placeholder-color: light-dark(#0f766e, #abb4e7);"><code><strong
    style="font-size: 1.25em; color: var(--keyword-color);">while </strong> <em
    style="font: italic 0.9em sans-serif; color: var(--placeholder-color);">*условие*</em><strong
    style="font-size: 1.25em; color: var(--keyword-color);"> :</strong>
    <em style="font: italic 0.9em sans-serif; color: var(--placeholder-color);">*тяло*</em>
    <em style="font: italic 0.9em sans-serif; color: var(--placeholder-color);">*тяло*</em>
    <em style="font: italic 0.9em sans-serif; color: var(--placeholder-color);">*тяло*</em></code></pre>

Как точно работи?
1. Проверява дали условието е вярно
2. Ако е вярно, изпълнява тялото веднъж. Ако не, приключва.
3. Проверява дали условието е вярно
4. Ако е вярно, изпълнява тялото веднъж. Ако не, приключва
5. Проверява дали условието е вярно
6. Ако е вярно, изпълнява тялото веднъж. Ако не, приключва
7. ...


## 1. Пример: Числата от 1 до 10

```python
x = 1
while x <= 10:
    print(x)
    x = x + 1
print("Край")
```

**На конзолата**

```text
1
2
3
4
5
6
7
8
9
10
Край
```

## 2. Пример: Въвеждане на парола

```python
print("Въведи паролата:")
password = input()

while password != "banana":
    print("Опитай пак:")
    password = input()

print("Вярна парола!")
```
