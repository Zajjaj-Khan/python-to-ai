# JavaScript → Python cheat sheet

**Python 3.12 · Modern JavaScript · Node.js 24.2+ for server examples**

Look up a JavaScript expression and read across for the Python equivalent. Rows with **→** show an evaluated result or the exception raised. Use the index for a topic, or search for a method or symbol such as `.reduce(`, `??`, `:=` or `yield from`.

### Quick index

| Start here | Work with data | Build and maintain |
| --- | --- | --- |
| [01 First translations](#01-first-translations) | [11 Strings and Unicode](#11-strings-and-unicode) | [21 Classes and protocols](#21-classes-and-protocols) |
| [02 Types and conversions](#02-types-and-conversions) | [12 Lists and tuples](#12-lists-and-tuples) | [22 Decorators and context managers](#22-decorators-and-context-managers) |
| [03 Arithmetic operators](#03-arithmetic-operators) | [13 Dictionaries and sets](#13-dictionaries-and-sets) | [23 Pattern matching](#23-pattern-matching) |
| [04 Comparisons and truth](#04-comparisons-and-truth) | [14 Transform and sort](#14-transform-and-sort) | [24 Exceptions and cleanup](#24-exceptions-and-cleanup) |
| [05 Assignment and special syntax](#05-assignment-and-special-syntax) | [15 Iterators and generators](#15-iterators-and-generators) | [25 Async and concurrency](#25-async-and-concurrency) |
| [06 Bitwise operators](#06-bitwise-operators) | [16 Useful standard library tools](#16-useful-standard-library-tools) | [26 Type hints](#26-type-hints) |
| [07 Operator precedence](#07-operator-precedence) | [17 Numbers and precision](#17-numbers-and-precision) | [27 Modules and environments](#27-modules-and-environments) |
| [08 Branches and loops](#08-branches-and-loops) | [18 Regex and bytes](#18-regex-and-bytes) | [28 Testing and debugging](#28-testing-and-debugging) |
| [09 Functions and scope](#09-functions-and-scope) | [19 JSON, dates and time](#19-json-dates-and-time) | [29 Practical recipes](#29-practical-recipes) |
| [10 Unpacking and slicing](#10-unpacking-and-slicing) | [20 Files, CSV and paths](#20-files-csv-and-paths) | [30 Keywords and built-ins](#30-keywords-and-built-ins) |

**Reading the snippets.** Table entries are independent fragments. `xs` and `ys` are arrays or lists, `d` is a plain object or dictionary, `s` is text, `a` and `b` are numbers unless specified. Names like `f` and `work` stand for your functions. A header ending in `:` needs an indented body. Each fenced Python or JavaScript program includes its own setup.

## 01 First translations

| Task | JavaScript | Python | Watch for |
| --- | --- | --- | --- |
| Print | `console.log("hi", name)` | `print("hi", name)` | Use `sep=` and `end=` to change separators and line endings. |
| Declare or rebind | `let count = 0` | `count = 0` | Assignment binds a name to an object. |
| Constant convention | `const MAX_RETRIES = 3` | `MAX_RETRIES = 3` | Uppercase signals intent. Python allows reassignment. |
| Boolean and null | `true, false, null` | `True, False, None` | Use `is None` to test for absence. |
| Comment | `// next row` | `# next row` | For a JS `/* … */` block, prefix each Python comment line with `#`. |
| Block | `if (ready) { run() }` | `if ready: run()` | Usually put the body on the next line with four spaces. |
| Text interpolation | `` `Hi, ${name}!` `` | `f"Hi, {name}!"` | Prefix the string with `f`. |
| Length | `xs.length` | `len(xs)` | Also works on text, dictionaries and sets. |
| Last item | `xs.at(-1)` | `xs[-1]` | An empty list raises `IndexError`. |
| Object field | `user.name` | `user["name"]` | Use brackets for dictionary keys. `user.name` accesses an attribute. |
| Missing key default | `Object.hasOwn(d, "n") ? d.n : 0` | `d.get("n", 0)` | An explicit null value stays `None`. |
| Loop over values | `for (const x of xs) { console.log(x) }` | `for x in xs: print(x)` | Use `enumerate` for indices too. |
| Transform | `xs.map(x => x * 2)` | `[x * 2 for x in xs]` | The expression before `for` produces each item. |
| Filter | `xs.filter(x => x > 0)` | `[x for x in xs if x > 0]` | Put the condition after the loop. |
| Sum | `xs.reduce((a, x) => a + x, 0)` | `sum(xs)` | An empty input gives `0`. |
| Short function | `const double = x => x * 2` | `def double(x): return x * 2` | Use `def` for named functions. |
| No explicit return | `undefined` | `None` | Python has no separate `undefined` value. |
| Run a script | `node app.js` | `python app.py` | Your launcher may be `python3` or `py`. See [setup](#27-modules-and-environments). |

**Read a real translation.** Both versions total the amounts of paid records and keep zero as a valid amount.

```javascript
const rows = [
  { status: "paid", amount: 50 },
  { status: "open", amount: 20 },
  { status: "paid", amount: 0 },
]
const total = rows
  .filter(row => row.status === "paid")
  .reduce((sum, row) => sum + row.amount, 0)
console.log(total) // 50
```

```python
rows = [
    {"status": "paid", "amount": 50},
    {"status": "open", "amount": 20},
    {"status": "paid", "amount": 0},
]
total = sum(row["amount"] for row in rows if row["status"] == "paid")
print(total)  # 50
```

[Back to index](#quick-index)

## 02 Types and conversions

| Value or operation | JavaScript | Python | Practical difference |
| --- | --- | --- | --- |
| Whole number | `42` | `42` | Python `int` supports arbitrary precision within available memory. |
| Large integer | `9007199254740993n` | `9007199254740993` | JS `BigInt` arithmetic usually requires both operands to be BigInts. |
| Real number | `1.25e3` | `1.25e3` | Both use binary floating point here. |
| Numeric separators | `1_000_000` | `1_000_000` | Separators have no effect on the value. |
| Bases | `0xff, 0o17, 0b101` | `0xff, 0o17, 0b101` | Hexadecimal, octal and binary. |
| Complex number | Library or pair | `3 + 4j` | Use `z.real`, `z.imag` and `z.conjugate()`. |
| Sequence | `[1, 2]` | `[1, 2]` | Python lists are mutable and dense. |
| Fixed sequence | `Object.freeze([1, 2])` | `(1, 2)` | Tuple immutability is shallow. A one-item tuple needs a comma. |
| Mapping | `new Map([["id", 7]])` | `{"id": 7}` | Python keys must be hashable. A list cannot be a key. |
| Distinct values | `new Set([1, 2])` | `{1, 2}` | `{}` is an empty dictionary. Use `set()` for an empty set. |
| Immutable set | No direct built-in | `frozenset([1, 2])` | Useful as a dictionary key. |
| Text conversion | `String(x)` | `str(x)` | Boolean and null spellings differ. |
| Inspect a value | `console.dir(x)` | `print(repr(x))` | `repr` exposes quotes and escaped characters. |
| Type inspection | `typeof x` | `type(x)` | The result in Python is a type object. Use `type(x).__name__` for its name. |
| Instance test | `x instanceof User` | `isinstance(x, User)` | Subclasses pass. Use `type(x) is User` for the exact type. |
| Array or list test | `Array.isArray(x)` | `isinstance(x, list)` | Use `isinstance(x, (list, tuple))` to accept both. |
| Integer text | `Number.parseInt(s, 10)` | `int(s, 10)` | Python requires a valid complete integer string. |
| Base conversion | `Number.parseInt("ff", 16)` | `int("ff", 16)` | `int("0xff", 0)` detects the prefix. |
| Floating text | `Number("2.5")` | `float("2.5")` | Invalid text commonly raises `ValueError` in Python. |
| Boolean conversion | `Boolean(x)` | `bool(x)` | A nonempty string such as `"false"` is truthy. |
| Character by number | `String.fromCodePoint(65)` | `chr(65)` | Both produce `"A"`. |
| Number by character | `"A".codePointAt(0)` | `ord("A")` | `ord` expects one character for a string input. |
| Unique marker | `Symbol("missing")` | `object()` | Store the marker once and compare by identity. |

| Check | JavaScript → result | Python → result | What changes |
| --- | --- | --- | --- |
| Missing name | `typeof missingName` → `'undefined'` | `missing_name` → `NameError` | Reading an unbound Python name raises `NameError`. JS `typeof` tolerates undeclared names. |
| Prefix parsing | `parseInt("12px", 10)` → `12` | `int("12px")` → `ValueError` | Validate or extract the numeric portion first. |
| Empty string | `Number("")` → `0` | `float("")` → `ValueError` | A blank field needs an explicit policy. |
| Truncation | `Math.trunc(-2.9)` → `-2` | `int(-2.9)` → `-2` | Both move toward zero. |
| Mixed addition | `"5" + 2` → `'52'` | `"5" + 2` → `TypeError` | Convert deliberately with `str` or `int`. |
| Boolean as number | `true === 1` → `false` | `True == 1` → `True` | Python `bool` subclasses `int`. |
| Large value | `9007199254740992 + 1` → `9007199254740992` | `9007199254740992 + 1` → `9007199254740993` | JS Number loses integer precision here. |

[Back to index](#quick-index)

## 03 Arithmetic operators

| Check | JavaScript → result | Python → result | What changes |
| --- | --- | --- | --- |
| Addition | `9 + 4` → `13` | `9 + 4` → `13` | Strings and lists also support concatenation in Python. |
| Subtraction | `9 - 4` → `5` | `9 - 4` → `5` | Sets use the symbol for difference. |
| Multiplication | `9 * 4` → `36` | `9 * 4` → `36` | Python can also repeat sequences. |
| True division | `8 / 4` → `2` | `8 / 4` → `2.0` | Dividing two Python integers with `/` produces a float. |
| Floor division | `Math.floor(-7 / 3)` → `-3` | `-7 // 3` → `-3` | Rounds down toward negative infinity. |
| Integer truncation | `-7n / 3n` → `-2n` | `int(-7 / 3)` → `-2` | The float conversion is only suitable for modest values. |
| String concatenation | `"ab" + "cd"` → `'abcd'` | `"ab" + "cd"` → `'abcd'` | In both languages, two strings concatenate. |
| Array addition | `[1] + [2]` → `'12'` | `[1] + [2]` → `[1, 2]` | JS converts these arrays to strings. Python builds a new list. |
| Negative remainder | `-7 % 3` → `-1` | `-7 % 3` → `2` | For integers, JS follows the dividend’s sign and Python follows the divisor’s. |
| Negative divisor | `7 % -3` → `1` | `7 % -3` → `-2` | Python maintains `a == (a // b) * b + a % b` for integers and nonzero `b`. |
| Quotient and remainder | `[Math.floor(7 / 3), 7 % 3]` → `[ 2, 1 ]` | `divmod(7, 3)` → `(2, 1)` | Get both in one call. |
| Exponentiation | `2 ** 3 ** 2` → `512` | `2 ** 3 ** 2` → `512` | Groups from the right. |
| Unary minus | `-(2 ** 2)` → `-4` | `-2 ** 2` → `-4` | In JS, parenthesize the power or its negative base. |
| Negative exponent | `2 ** -2` → `0.25` | `2 ** -2` → `0.25` | Power binds loosely to a sign on its right. |
| Unary plus | `+"42"` → `42` | `+"42"` → `TypeError` | Python’s unary plus expects a numeric operand. |
| Repeat text | `"ha".repeat(3)` → `'hahaha'` | `"ha" * 3` → `'hahaha'` | Repeating a list copies references to its items. |
| Division by zero | `1 / 0` → `Infinity` | `1 / 0` → `ZeroDivisionError` | The JS result here uses Number arithmetic. |

**Other uses.** `A @ B` calls the matrix multiplication protocol on supported objects. Built-in Python lists do not implement it. `pow(2, 10)` equals `2 ** 10`. `"id=%04d" % 7` is older string formatting syntax, equivalent here to `f"id={7:04d}"`.

[Back to index](#quick-index)

## 04 Comparisons and truth

| Task | JavaScript | Python | Watch for |
| --- | --- | --- | --- |
| Equal values | `a === b` | `a == b` | Closest intent for ordinary same-type values. Python has no `===`. |
| Unequal values | `a !== b` | `a != b` | Python does not coerce numeric strings into numbers for this comparison. |
| Loose equality | `a == b` | Convert both sides explicitly | Choose a shared type before comparing. |
| Same object | `left === right` | `left is right` | Use with object references or singletons. Avoid `is` for numbers and strings. |
| Different objects | `left !== right` | `left is not right` | Two distinct lists can contain equal values. |
| Order | `a < b, a <= b, a > b, a >= b` | `a < b, a <= b, a > b, a >= b` | Ordering unrelated Python types can raise `TypeError`. |
| Inside a range | `lo <= x && x < hi` | `lo <= x < hi` | Python evaluates the middle expression once. |
| Contains a value | `xs.includes(x)` | `x in xs` | For strings, this checks a substring. |
| Does not contain | `!xs.includes(x)` | `x not in xs` | A membership check can consume an iterator. |
| Contains a key | `Object.hasOwn(d, k)` | `k in d` | JS `k in obj` also traverses the prototype chain. |
| Logical AND | `a && b` | `a and b` | Stops at the first falsy operand, otherwise returns the last. |
| Logical OR | `a \|\| b` | `a or b` | Stops at the first truthy operand, otherwise returns the last. |
| Logical NOT | `!a` | `not a` | Produces a boolean. |
| Force boolean | `!!a` | `bool(a)` | See the evaluated cases below. |
| Conditional value | `ok ? yes : no` | `yes if ok else no` | Only the chosen branch runs. |
| Nullish default | `x ?? fallback` | `x if x is not None else fallback` | Keeps `0`, `False` and empty strings. Store a computed value in `x` first. |
| Optional key | `user?.name` | `user.get("name") if user is not None else None` | Assumes a dictionary or `None`. |
| Optional attribute | `user?.name` | `getattr(user, "name", None)` | For objects with attributes. |
| Optional call | `fn?.(x)` | `fn(x) if fn is not None else None` | Both require a callable when present. |

| Check | JavaScript → result | Python → result | What changes |
| --- | --- | --- | --- |
| Boolean false | `Boolean(false)` → `false` | `bool(False)` → `False` | The boolean itself is falsy. |
| Explicit absence | `Boolean(null)` → `false` | `bool(None)` → `False` | Both indicate absence here. |
| Empty array or list | `Boolean([])` → `true` | `bool([])` → `False` | An empty Python container is falsy. |
| Empty object or dict | `Boolean({})` → `true` | `bool({})` → `False` | Use a length check in JS. |
| Not a number | `Boolean(NaN)` → `false` | `bool(float("nan"))` → `True` | Use a dedicated NaN test. |
| Text that says false | `Boolean("false")` → `true` | `bool("false")` → `True` | Parse configuration text explicitly. |
| Zero with fallback | `0 ?? 9` → `0` | `0 or 9` → `9` | `or` overwrites valid falsy values. |
| Null value in a field | `({n: null}).n ?? 9` → `9` | `{"n": None}.get("n", 9)` → `None` | `get` applies the default only when the key is missing. |
| Equal content | `[1, 2] === [1, 2]` → `false` | `[1, 2] == [1, 2]` → `True` | Python compares lists element by element. |
| Loose comparison | `"0" == 0` → `true` | `"0" == 0` → `False` | JavaScript applies coercion. |
| Not equal | `"2" != 2` → `false` | `"2" != 2` → `True` | The loose JS form coerces the string. Use `!==` for a strict JS test. |
| Chained comparison | `3 < 2 < 1` → `true` | `3 < 2 < 1` → `False` | Write `3 < 2 && 2 < 1` in JS. |
| Index versus value | `0 in [42]` → `true` | `0 in [42]` → `False` | JS tests whether index 0 exists. Python searches the values. |

**Keep missing, null and zero distinct.** Use one private sentinel when all three states matter.

```python
MISSING = object()

def read_limit(payload):
    value = payload.get("limit", MISSING)
    if value is MISSING:
        return "use default"
    if value is None:
        return "disabled"
    return value

assert [read_limit(d) for d in ({}, {"limit": None}, {"limit": 0})] == [
    "use default", "disabled", 0
]
```

[Back to index](#quick-index)

## 05 Assignment and special syntax

| Task | JavaScript | Python | Details |
| --- | --- | --- | --- |
| Simple assignment | `x = 3` | `x = 3` | Declare the JS variable first. Ordinary Python assignment is a statement. |
| Assign once to two names | `a = b = 0` | `a = b = 0` | With a mutable value both names reference the same object. |
| Swap two values | `[a, b] = [b, a]` | `a, b = b, a` | Python evaluates the right side before rebinding. |
| Update arithmetic | `+= -= *= /= %= **=` | `+= -= *= /= %= **=` | `+=` can mutate a list in place. `xs = xs + ys` builds a new list. |
| Other arithmetic updates | `x = Math.floor(x / y)` | `x //= y` | Matrix objects can also support `@=`. |
| Bitwise updates | `&= \|= ^= <<= >>=` | `&= \|= ^= <<= >>=` | Python sets also support `&=`, `\|=`, `^=` and `-=`. |
| Unsigned right shift update | `x >>>= n` | `x = (x & 0xffffffff) >> (n & 31)` | For integer operands using JS Number’s 32-bit behavior. |
| Increment or decrement | `x++` or `x--` | `x += 1` or `x -= 1` | Use a statement. `++x` in Python applies unary plus twice. |
| Use old value then increment | `const old = x++` | `old, x = x, x + 1` | For a simple numeric variable. |
| Assignment in a condition | `if ((n = xs.length) > 5)` | `if (n := len(xs)) > 5:` | The walrus operator binds a name and returns the value. |
| AND assignment | `x &&= f()` | `if x: x = f()` | For a simple variable. Truth rules differ. |
| OR assignment | `x \|\|= f()` | `if not x: x = f()` | Use when every falsy value needs replacing. |
| Nullish assignment | `x ??= f()` | `if x is None: x = f()` | Preserves all non-None values. |
| Delete a key | `delete d[k]` | `del d[k]` | Python raises `KeyError` for a missing key. `d.pop(k, None)` tolerates it. |
| Delete a list item | `xs.splice(i, 1)` | `del xs[i]` | JS `delete xs[i]` would leave a hole. |
| Discard a result | `void f()` | `f()` | As a statement, Python ignores the result. |
| Comma expression | `(f(), g())` | Call `f()` and then `g()` on separate lines | In Python `(f(), g())` creates a pair of results. |
| Construct an instance | `new User(name)` | `User(name)` | Calling the class creates the instance. |
| Instance context | `this.name` | `self.name` | `self` is an explicit method parameter. |
| Delegate to a generator | `yield* values` | `yield from values` | Valid in synchronous Python generators. |
| Spread in a list | `[0, ...xs, 9]` | `[0, *xs, 9]` | Use `**` to unpack mappings. |
| Placeholder | Empty block `{}` | `pass` | `...` is also a real value, the singleton `Ellipsis`. |
| Decorate a function | `const wrapped = trace(fn)` | `wrapped = trace(fn)` | `@trace` above a Python definition applies the decorator at definition time. |

[Back to index](#quick-index)

## 06 Bitwise operators

Use integer operands here. JavaScript Number bitwise operations work on 32-bit words and mask shift counts to five bits. Python integers have no fixed width, and negative shift counts raise `ValueError`. JS BigInt has its own rules and lacks `>>>`.

| Check | JavaScript → result | Python → result | What changes |
| --- | --- | --- | --- |
| AND | `6 & 3` → `2` | `6 & 3` → `2` | Keep bits present in both. |
| OR | `6 \| 3` → `7` | `6 \| 3` → `7` | Keep bits present in either. |
| XOR | `6 ^ 3` → `5` | `6 ^ 3` → `5` | Keep bits present in exactly one. Use `**` for powers. |
| Complement | `~5` → `-6` | `~5` → `-6` | For Python integers, `~x == -x - 1`. |
| Left shift | `3 << 2` → `12` | `3 << 2` → `12` | Moves bits left by two. |
| Signed right shift | `-9 >> 2` → `-3` | `-9 >> 2` → `-3` | Python rounds down when shifting signed integers. |
| Zero-fill right shift | `-1 >>> 1` → `2147483647` | `(-1 & 0xffffffff) >> 1` → `2147483647` | First restrict the value to 32 bits. |
| Width limit | `1 << 32` → `1` | `1 << 32` → `4294967296` | JS masks the count to zero here. |
| Test a flag | `(5 & 4) !== 0` → `true` | `(5 & 4) != 0` → `True` | Parentheses avoid cross-language precedence bugs. |
| Set a flag | `5 \| 2` → `7` | `5 \| 2` → `7` | Use `\|=` to update the value. |
| Clear a flag | `7 & ~2` → `5` | `7 & ~2` → `5` | The mask clears only the selected bit. |
| Toggle a flag | `5 ^ 4` → `1` | `5 ^ 4` → `1` | Applying it twice restores the original. |
| Low byte | `0x12ff & 0xff` → `255` | `0x12ff & 0xff` → `255` | Keep the lowest eight bits. |
| Binary display | `(13).toString(2)` → `'1101'` | `format(13, "08b")` → `'00001101'` | Python’s format adds leading zeroes. |
| Count set bits | `(13).toString(2).split("1").length - 1` → `3` | `(13).bit_count()` → `3` | Python counts ones in the absolute value. |
| Minimum bits | `(13).toString(2).length` → `4` | `(13).bit_length()` → `4` | For zero, Python returns `0`. |

[Back to index](#quick-index)

## 07 Operator precedence

Read **each column independently**, from tightest binding to loosest. Rows give rank within a language. Operators on the same row across languages need not be equivalent. Parentheses make mixed expressions easier to port.

| Rank | Python expression groups | JavaScript expression groups |
| --- | --- | --- |
| 1 | Grouping and displays `(...)`, `[...]`, `{...}` | Grouping `(...)` |
| 2 | Index, slice, call, attribute | Member access, computed access, optional chains, calls, `new C()`, `import()` |
| 3 | `await x` | `new C` without arguments |
| 4 | `**` | Postfix `x++`, `x--` |
| 5 | Unary `+`, `-`, `~` | Prefix `++`, `--`, `!`, `~`, unary `+` and `-`, `typeof`, `void`, `delete`, `await` |
| 6 | `*`, `@`, `/`, `//`, `%` | `**` |
| 7 | Binary `+`, `-` | `*`, `/`, `%` |
| 8 | `<<`, `>>` | Binary `+`, `-` |
| 9 | `&` | `<<`, `>>`, `>>>` |
| 10 | `^` | `<`, `<=`, `>`, `>=`, `in`, `instanceof` |
| 11 | `\|` | `==`, `!=`, `===`, `!==` |
| 12 | `<`, `<=`, `>`, `>=`, `==`, `!=`, `in`, `not in`, `is`, `is not` | `&` |
| 13 | `not` | `^` |
| 14 | `and` | `\|` |
| 15 | `or` | `&&` |
| 16 | `a if test else b` | `\|\|`, `??` |
| 17 | `lambda` | Assignment forms, `?:`, `=>`, `yield`, `yield*` |
| 18 | `:=` | Comma expression |

**Three rules worth remembering**

- Powers and conditional expressions associate to the right. Python allows `2 ** -1`. For a negative base, write `(-2) ** 2`.
- JS requires parentheses when combining `??` directly with `&&` or `||`. Use `x if x is not None else fallback` to preserve zero in Python.
- Python’s `not a == b` means `not (a == b)`. JS `!a === b` negates `a` first. In `if (n := len(xs)) > 0:` the parentheses keep `n` numeric.

[Back to index](#quick-index)

## 08 Branches and loops

| Task | JavaScript | Python | Watch for |
| --- | --- | --- | --- |
| If and else | `if (ok) { go() } else { stop() }` | `if ok:` … `else:` | Use a colon at the end of each header. |
| Another condition | `else if (n > 0)` | `elif n > 0:` | Exactly one branch of a chain runs. |
| Several cases | `switch (status)` | `match status:` | Python matches patterns and has no fall-through. |
| Values | `for (const x of xs)` | `for x in xs:` | Avoid looping over indices unless you need them. |
| Count up | `for (let i = 0; i < n; i++)` | `for i in range(n):` | The stop value is excluded. |
| Count down | `for (let i = 5; i > 0; i--)` | `for i in range(5, 0, -1):` | Produces `5, 4, 3, 2, 1`. |
| Step by two | `for (let i = 1; i < 10; i += 2)` | `for i in range(1, 10, 2):` | Produces odd numbers below ten. |
| Index and value | `for (const [i, x] of xs.entries())` | `for i, x in enumerate(xs):` | Use `enumerate(xs, start=1)` for display numbers. |
| Keys | `for (const k of Object.keys(d))` | `for k in d:` | Iterating a Python dictionary yields keys. |
| Pairs | `for (const [k, v] of Object.entries(d))` | `for k, v in d.items():` | Avoid changing dictionary size during iteration. |
| Parallel sequences | `xs.map((x, i) => [x, ys[i]])` | `list(zip(xs, ys))` | Python stops at the shorter input. Use `strict=True` to detect unequal lengths. |
| Repeat while true | `while (ready)` | `while ready:` | Recheck the condition before each iteration. |
| Run at least once | `do { work() } while (ok())` | `while True:` … `if not ok(): break` | Place the test after the work. |
| Skip this iteration | `continue` | `continue` | Moves to the next iteration. |
| Leave loop | `break` | `break` | Leaves the innermost loop. Python has no labeled break. |
| Exhausted loop | Usually track a flag | `for … else:` or `while … else:` | The `else` runs on normal completion, including zero iterations. A `break` skips it. |
| Read until sentinel | `while ((s = read()) !== "")` | `while (s := read()) != "":` | Use an explicit check if zero is valid. |

**Find the first failed job.** The `else` belongs to the loop.

```python
jobs = [{"id": 4, "ok": True}, {"id": 7, "ok": False}]
for job in jobs:
    if not job["ok"]:
        print("First failure", job["id"])  # First failure 7
        break
else:
    print("All jobs passed")
```

[Back to index](#quick-index)

## 09 Functions and scope

| Task | JavaScript | Python | Watch for |
| --- | --- | --- | --- |
| Named function | `function add(a, b) { return a + b }` | `def add(a, b): return a + b` | Executing `def` binds the name. Call it after the definition runs. |
| Inline expression | `x => x * x` | `lambda x: x * x` | A lambda body is one expression. |
| Default parameter | `function page(n = 1) {}` | `def page(n=1): ...` | Python evaluates default objects once when the definition runs. |
| Named argument | `page({size: 20})` | `page(size=20)` | Python checks the keyword against the signature unless it accepts `**kwargs`. |
| Rest arguments | `function f(...args) {}` | `def f(*args): ...` | `args` is a tuple. |
| Arbitrary keywords | `function f(options) {}` | `def f(**kwargs): ...` | `kwargs` is a dictionary. |
| Unpack a call | `f(...xs)` | `f(*xs)` | The iterable supplies positional arguments. |
| Unpack named values | `f(options)` | `f(**options)` | Python keys must be strings. Duplicate arguments raise `TypeError`. |
| Positional only | Parameters by position | `def f(x, /, y): ...` | Arguments before `/` must be positional. |
| Keyword only | Usually an options object | `def f(x, *, limit): ...` | Arguments after bare `*` require a keyword. |
| Return several values | `return [x, y]` | `return x, y` | Python packs the values into a tuple. |
| Nested scope | Closures capture bindings | `nonlocal count` | Rebind an existing variable in an enclosing function. |
| Module variable | Assign to outer binding | `global count` | Needed inside a function to rebind a module name. |
| Documentation | `/** Returns the total. */` | `"""Return the total."""` | A first string statement in a function, module or class is its docstring. |
| Call later | `() => send(id)` | `lambda: send(id)` | Python looks up captured names when called. |
| Freeze a loop value | `xs.map(x => () => x)` | `[lambda x=x: x for x in xs]` | Each default captures that iteration’s value. |

**Avoid a shared default list.** A fresh list is created on each omitted argument. A caller-supplied list is still updated.

```python
def add_tag(tag, /, tags=None, *, upper=False):
    if tags is None:
        tags = []
    tags.append(tag.upper() if upper else tag)
    return tags

assert add_tag("api", upper=True) == ["API"]
assert add_tag("db") == ["db"]
```

**Scope rule.** A Python `if` or `for` does not create a new local scope. A comprehension keeps its loop variable local. Assigning a name anywhere in a function normally makes it local throughout that function. Reading it before that assignment can raise `UnboundLocalError`.

[Back to index](#quick-index)

## 10 Unpacking and slicing

For a sequence `xs`, read `xs[start:stop:step]` as “start here, stop before this index, move by this much.” Omitted limits depend on the direction. A step of zero is invalid.

| Task | JavaScript | Python | Watch for |
| --- | --- | --- | --- |
| First two items | `const [a, b] = xs` | `a, b = xs` | Python requires exactly two items here. |
| First and rest | `const [first, ...rest] = xs` | `first, *rest = xs` | The starred target receives a list. |
| First, middle and last | `[xs[0], xs.slice(1, -1), xs.at(-1)]` | `first, *middle, last = xs` | Python requires at least two elements. |
| Skip one | `const [a, , c] = xs` | `a, _, c = xs` | Outside a pattern, `_` is an ordinary variable. |
| Nested unpacking | `const [id, [x, y]] = row` | `id_, (x, y) = row` | The nested shapes must match. |
| Named fields | `const {id: uid, name} = user` | `uid, name = user["id"], user["name"]` | Unpacking a dictionary directly gives its keys. |
| Combine iterables | `[...xs, ...ys]` | `[*xs, *ys]` | This builds a new list. |
| Combine mappings | `({...a, ...b})` | `{**a, **b}` | The last duplicate key wins. |
| Replace a slice | `xs.splice(1, 2, 8, 9)` | `xs[1:3] = [8, 9]` | A simple slice can grow or shrink. |
| Remove every other item | Filter by index | `del xs[::2]` | Extended slice assignment requires matching lengths. |
| Reusable slice | `xs.slice(1, 4)` | `xs[slice(1, 4)]` | Store the `slice` object to reuse the same boundaries. |

| Check | JavaScript → result | Python → result | What changes |
| --- | --- | --- | --- |
| Prefix | `"abcde".slice(0, 3)` → `'abc'` | `"abcde"[:3]` → `'abc'` | First three characters. |
| Suffix | `"abcde".slice(-2)` → `'de'` | `"abcde"[-2:]` → `'de'` | Last two characters. |
| Middle | `"abcde".slice(1, -1)` → `'bcd'` | `"abcde"[1:-1]` → `'bcd'` | Remove first and last. |
| Stride | `[0,1,2,3,4].filter((_, i) => i % 2 === 0)` → `[ 0, 2, 4 ]` | `[0,1,2,3,4][::2]` → `[0, 2, 4]` | Take every other element. |
| Reverse | `[1,2,3].toReversed()` → `[ 3, 2, 1 ]` | `[1,2,3][::-1]` → `[3, 2, 1]` | Produces a shallow copy. |
| Beyond the end | `[1,2].slice(9)` → `[]` | `[1,2][9:]` → `[]` | Slices clamp boundaries. |
| Missing index | `[1,2][9]` → `undefined` | `[1,2][9]` → `IndexError` | A single index is strict in Python. |

[Back to index](#quick-index)

## 11 Strings and Unicode

Strings are immutable. Assign the returned string when you need the change to persist.

| Task | JavaScript | Python | Watch for |
| --- | --- | --- | --- |
| Multiline literal | `` `line 1\nline 2` `` | `"""line 1\nline 2"""` | Both delimiters also allow actual line breaks. |
| Raw text | `` String.raw`a\b` `` | `r"a\b"` | Useful for regexes. A raw Python literal cannot end with an odd number of backslashes. |
| Upper or lower | `s.toUpperCase(), s.toLowerCase()` | `s.upper(), s.lower()` | For Unicode caseless comparison, consider `s.casefold()`. |
| Normalize Unicode | `s.normalize("NFC")` | `unicodedata.normalize("NFC", s)` | Import `unicodedata`. Visually similar strings can use different code points. |
| Trim both ends | `s.trim()` | `s.strip()` | `strip("ab")` strips any run of those characters at either end. |
| Trim one side | `s.trimStart(), s.trimEnd()` | `s.lstrip(), s.rstrip()` | The middle stays unchanged. |
| Remove exact prefix | `s.startsWith("id:") ? s.slice(3) : s` | `s.removeprefix("id:")` | `removesuffix(".csv")` does the same at the end. |
| Prefix or suffix test | `s.startsWith("A"), s.endsWith("Z")` | `s.startswith("A"), s.endswith("Z")` | Try `s.endswith((".csv", ".tsv"))` for alternatives. |
| Find from left | `s.indexOf("ab")` | `s.find("ab")` | Both return `-1` on a miss. `s.index("ab")` raises instead. |
| Find from right | `s.lastIndexOf("ab")` | `s.rfind("ab")` | `rindex` raises on a miss. |
| Count substrings | `s.split("ab").length - 1` | `s.count("ab")` | Counts non-overlapping occurrences. |
| Replace first | `s.replace("a", "b")` | `s.replace("a", "b", 1)` | The count argument matters. |
| Replace all | `s.replaceAll("a", "b")` | `s.replace("a", "b")` | Without a count Python replaces every match. |
| Split at delimiter | `s.split(",")` | `s.split(",")` | Explicit separators preserve empty fields. |
| Split on whitespace | `s.trim().split(/\s+/)` | `s.split()` | Python produces `[]` for whitespace-only input. |
| Split from the right | Find the last delimiter | `s.rsplit("/", 1)` | At most two pieces. |
| Split once and keep separator | Use `indexOf` and `slice` | `s.partition("=")` | Always a triple. A miss gives `(s, "", "")`. |
| Lines | `s.split(/\r?\n/)` | `s.splitlines()` | Python omits a final empty line caused by one trailing newline. |
| Join strings | `xs.join(", ")` | `", ".join(xs)` | Use `", ".join(map(str, xs))` for numbers. |
| Pad left or right | `s.padStart(6, "0"), s.padEnd(6, ".")` | `s.rjust(6, "0"), s.ljust(6, ".")` | Python fill must be one character. |
| Signed zero padding | Handle the sign separately | `"-7".zfill(4)` | Gives `"-007"`. |
| Digits | `/^[0-9]+$/.test(s)` | `s.isascii() and s.isdecimal()` | `isdigit` alone accepts some additional Unicode characters. |
| Character classes | Regular expressions | `s.isalpha(), s.isalnum(), s.isspace()` | Empty strings return `False` for these tests. |

| Check | JavaScript → result | Python → result | What changes |
| --- | --- | --- | --- |
| Emoji length | `"🐍".length` → `2` | `len("🐍")` → `1` | JS counts UTF-16 units. Python counts Unicode code points. A visible character can span several code points. |
| Split limit | `"a:b:c".split(":", 1)` → `[ 'a' ]` | `"a:b:c".split(":", 1)` → `['a', 'b:c']` | JS limits output entries. Python limits splits. |
| Replace default | `"aaa".replace("a", "x")` → `'xaa'` | `"aaa".replace("a", "x")` → `'xxx'` | One replacement versus all. |
| Unicode case | `"Straße".toLowerCase()` → `'straße'` | `"Straße".casefold()` → `'strasse'` | Case folding can expand a character. |
| Literal prefix | `"ababaX".replace(/^ab/, "")` → `'abaX'` | `"ababaX".lstrip("ab")` → `'X'` | Use `removeprefix("ab")` for the exact JS intent. |

### Formatting values

| Need | Python | Result |
| --- | --- | --- |
| Two decimals | `f"{12.5:.2f}"` | `12.50` |
| Thousands and decimals | `f"{12345.6:,.2f}"` | `12,345.60` |
| Percentage | `f"{0.125:.1%}"` | `12.5%` |
| Four digits | `f"{23:04d}"` | `0023` |
| Signed number | `f"{7:+d}"` | `+7` |
| Centered text | `f"{'ok':.^6}"` | `..ok..` |
| Uppercase hexadecimal | `f"{255:04X}"` | `00FF` |
| Scientific notation | `f"{1250:.2e}"` | `1.25e+03` |
| Debug expression | `f"{2 + 3=}"` | `2 + 3=5` |
| Quoted representation | `f"{'hi'!r}"` | `'hi'` |
| Literal braces | `f"{{id}}"` | `{id}` |

[Back to index](#quick-index)

## 12 Lists and tuples

| Task | JavaScript | Python | Watch for |
| --- | --- | --- | --- |
| Empty list | `const xs = []` | `xs = []` | Prefer the literal for an empty list. |
| Pre-fill | `Array(4).fill(0)` | `[0] * 4` | Safe for immutable values like zero. |
| Independent rows | `Array.from({length: 3}, () => [])` | `[[] for _ in range(3)]` | `[[]] * 3` aliases one inner list. |
| Append one | `xs.push(x)` | `xs.append(x)` | JS returns the new length. Python returns `None`. |
| Append many | `xs.push(...ys)` | `xs.extend(ys)` | `append(ys)` adds one nested object. |
| Prepend one | `xs.unshift(x)` | `xs.insert(0, x)` | For frequent front operations, use `collections.deque`. |
| Insert at index | `xs.splice(i, 0, x)` | `xs.insert(i, x)` | Inserts before the existing item. |
| Take last | `xs.pop()` | `xs.pop()` | Empty Python list raises `IndexError`. |
| Take first | `xs.shift()` | `xs.pop(0)` | Shifts the remaining list items. |
| Take by position | `xs.splice(i, 1)[0]` | `xs.pop(i)` | Returns the removed value. |
| Remove by value | Find index and check it before `splice` | `xs.remove(x)` | Removes the first match. A miss raises `ValueError`. |
| Search position | `xs.indexOf(x)` | `xs.index(x)` | JS returns `-1` on a miss. Python raises `ValueError`. |
| Count matches | `xs.filter(v => v === x).length` | `xs.count(x)` | Equality behavior follows each language. |
| Concatenate | `xs.concat(ys)` | `xs + ys` | Makes a new list. |
| Shallow copy | `xs.slice()` | `xs.copy()` | Nested objects are still shared. `xs[:]` also works. |
| Deep copy | `structuredClone(xs)` | `copy.deepcopy(xs)` | Import `copy`. Supported object types differ. |
| Alias | `const ys = xs` | `ys = xs` | Mutating through either name affects the same object. |
| Reverse in place | `xs.reverse()` | `xs.reverse()` | Python returns `None`. Use `reversed(xs)` for an iterator. |
| Clear contents | `xs.length = 0` | `xs.clear()` | Other references see the change. |
| Convert iterable | `Array.from(it)` | `list(it)` | Consumes a one-shot iterator. |
| Immutable sequence | Frozen array as a rough match | `tuple(xs)` | A tuple is hashable when all its elements are hashable. |
| One-item tuple | No tuple syntax | `(x,)` | `(x)` alone groups an expression. |

**Mutation check**

```python
original = [[1], [2]]
shallow = original.copy()
shallow[0].append(9)
assert original == [[1, 9], [2]]
independent = [row.copy() for row in original]
independent[0].append(8)
assert original[0] == [1, 9]
```

[Back to index](#quick-index)

## 13 Dictionaries and sets

Use a dictionary for key-based lookup, a set for membership and a list when position or duplicates matter. Python dictionaries preserve insertion order. Set iteration order is unspecified in Python.

| Dictionary task | JavaScript | Python | Details |
| --- | --- | --- | --- |
| Create | `const d = {id: 7}` | `d = {"id": 7}` | Quote a literal string key. |
| Computed key | `({[k]: v})` | `{k: v}` | Python evaluates `k`. |
| Read required key | `d[k]` | `d[k]` | A missing Python key raises `KeyError`. |
| Read optional key | `map.get(k)` | `d.get(k)` | Defaults to `undefined` in JS Map and `None` in Python. |
| Set or replace | `map.set(k, v)` | `d[k] = v` | Updating an existing key keeps its position. |
| Insert if missing | `if (!map.has(k)) map.set(k, [])` | `d.setdefault(k, [])` | Returns the stored value. The proposed default expression runs on every call. |
| Count keys | `Object.keys(d).length` | `len(d)` | A JS Map exposes `.size`. |
| Keys, values, pairs | `Object.keys(d), Object.values(d), Object.entries(d)` | `d.keys(), d.values(), d.items()` | Python returns live views. Wrap with `list` for a snapshot. |
| Build from pairs | `Object.fromEntries(pairs)` | `dict(pairs)` | Last duplicate wins. A Python dictionary can retain non-string keys. |
| Pair separate inputs | `new Map(keys.map((k,i) => [k, vals[i]]))` | `dict(zip(keys, vals, strict=True))` | A length mismatch raises `ValueError` in Python. |
| Merge a copy | `({...a, ...b})` | `a \| b` | Right side wins for the same key. |
| Update in place | `Object.assign(a, b)` | `a.update(b)` | Python also has `a \|= b`. |
| Delete and return | Read then delete | `d.pop(k, None)` | The second argument handles a missing key. |
| Take newest pair | Track insertion order | `d.popitem()` | Raises `KeyError` on an empty dict. |
| Initialize keys | `Object.fromEntries(keys.map(k => [k, 0]))` | `dict.fromkeys(keys, 0)` | Mutable defaults are shared. Use `{k: [] for k in keys}` instead. |
| Common keys | Compare object keys | `a.keys() & b.keys()` | Key views support set operators. |
| Ordered deduplication | `[...new Set(xs)]` | `list(dict.fromkeys(xs))` | Keeps first appearances of hashable items. |

| Set task | JavaScript Set | Python set | Details |
| --- | --- | --- | --- |
| Construct | `new Set(xs)` | `set(xs)` | Use `set()` for an empty set. |
| Contains | `a.has(x)` | `x in a` | Average lookup time is constant. |
| Insert | `a.add(x)` | `a.add(x)` | Duplicates have no effect. |
| Insert many | Loop and call `add` | `a.update(xs)` | Accepts an iterable. |
| Discard if present | `a.delete(x)` | `a.discard(x)` | `a.remove(x)` raises `KeyError` when absent. |
| Union | `a.union(b)` | `a \| b` | All distinct members. |
| Intersection | `a.intersection(b)` | `a & b` | Common members. |
| Difference | `a.difference(b)` | `a - b` | Only in the first set. |
| Symmetric difference | `a.symmetricDifference(b)` | `a ^ b` | In exactly one set. |
| Subset | `a.isSubsetOf(b)` | `a <= b` | Use `a < b` for a proper subset. |
| Superset | `a.isSupersetOf(b)` | `a >= b` | Use `a > b` for a proper superset. |
| Disjoint | `a.isDisjointFrom(b)` | `a.isdisjoint(b)` | No common members. |

**Key collision.** Python treats `True`, `1` and `1.0` as equal keys with matching hashes. A dictionary containing all three assignments keeps one entry. JS Map distinguishes `true` and `1`.

[Back to index](#quick-index)

## 14 Transform and sort

Unless specified, these examples produce new collections. Comprehensions and generator expressions put the output expression first.

| Task | JavaScript | Python | Watch for |
| --- | --- | --- | --- |
| Map | `xs.map(f)` | `[f(x) for x in xs]` | `map(f, xs)` is lazy and passes one argument per input iterable. |
| Filter | `xs.filter(test)` | `[x for x in xs if test(x)]` | `filter(test, xs)` is lazy. |
| Transform after filter | `xs.filter(test).map(f)` | `[f(x) for x in xs if test(x)]` | One pass over `xs`. |
| Conditional mapping | `xs.map(x => x < 0 ? 0 : x)` | `[0 if x < 0 else x for x in xs]` | Preserves the number of items. |
| Flat map | `xs.flatMap(f)` | `[y for x in xs for y in f(x)]` | Loop order matches nested `for` statements. Here `f` returns an iterable. |
| Flatten one level | `rows.flat()` | `[x for row in rows for x in row]` | Assumes every row is iterable. |
| Side effects | `xs.forEach(f)` | `for x in xs: f(x)` | Use a loop when you do not need a new list. |
| Find first | `xs.find(test)` | `next((x for x in xs if test(x)), None)` | Use a sentinel if `None` can be a result. |
| Find position | `xs.findIndex(test)` | `next((i for i,x in enumerate(xs) if test(x)), -1)` | Stops on the first match. |
| Some | `xs.some(test)` | `any(test(x) for x in xs)` | Short-circuits. Empty input is `False`. |
| Every | `xs.every(test)` | `all(test(x) for x in xs)` | Short-circuits. Empty input is `True`. |
| Fold | `xs.reduce(f, seed)` | `functools.reduce(f, xs, seed)` | Import `functools`. Prefer built-ins for sum, minimum or maximum. |
| Sum selected values | `rows.reduce((s,r) => s + r.n, 0)` | `sum(r["n"] for r in rows)` | No intermediate list. |
| Index records | `new Map(rows.map(r => [r.id, r]))` | `{r["id"]: r for r in rows}` | Duplicate IDs keep the final record. |
| Collect distinct results | `new Set(xs.map(f))` | `{f(x) for x in xs}` | Set comprehension. |
| Numeric sort in place | `xs.sort((a,b) => a-b)` | `xs.sort()` | Python `list.sort()` returns `None`. |
| Sorted copy | `xs.toSorted((a,b) => a-b)` | `sorted(xs)` | JS default array sorting compares strings. |
| Descending | `xs.toSorted((a,b) => b-a)` | `sorted(xs, reverse=True)` | Both support stable sorting. |
| Sort by field | `rows.toSorted((a,b) => a.n-b.n)` | `sorted(rows, key=lambda r: r["n"])` | Python computes a key once per item. |
| Two fields | `rows.toSorted((a,b) => a.n-b.n \|\| b.id-a.id)` | `sorted(rows, key=lambda r: (r["n"], -r["id"]))` | Ascending `n` then descending numeric `id`. |
| Smallest or largest | `Math.min(...xs), Math.max(...xs)` | `min(xs), max(xs)` | `max(xs, default=None)` handles an empty iterable. |
| Largest record | Reduce by a field | `max(rows, key=lambda r: r["n"], default=None)` | Returns the original record. |
| Group records | `Object.groupBy(rows, r => r.status)` | `defaultdict(list)` and a loop | See the complete grouped totals example in section 29. |

| Check | JavaScript → result | Python → result | What changes |
| --- | --- | --- | --- |
| Default sort | `[2,10,1].sort()` → `[ 1, 10, 2 ]` | `sorted([2,10,1])` → `[1, 2, 10]` | The JS default sorts by string representation. |
| Empty every | `[].every(Boolean)` → `true` | `all([])` → `True` | No counterexample exists. |
| Empty some | `[].some(Boolean)` → `false` | `any([])` → `False` | No match exists. |
| Filter falsy values | `[0,1,"",[],2].filter(Boolean)` → `[ 1, [], 2 ]` | `list(filter(None, [0,1,"",[],2]))` → `[1, 2]` | An empty Python list drops out too. |
| Unique values | `[...new Set([true, 1, 2])]` → `[ true, 1, 2 ]` | `list(dict.fromkeys([True, 1, 2]))` → `[True, 2]` | Boolean and integer keys can coincide. |

[Back to index](#quick-index)

## 15 Iterators and generators

An **iterable** can supply an iterator. An **iterator** carries a position and is consumed as you read it. A **generator** is an iterator made by a generator function or expression.

| Task | JavaScript | Python | Watch for |
| --- | --- | --- | --- |
| Get iterator | `xs[Symbol.iterator]()` | `iter(xs)` | A list can produce fresh iterators repeatedly. |
| Advance | `it.next()` | `next(it)` | JS yields a result object. Python returns the item or raises `StopIteration`. |
| Advance with fallback | `it.next().value` | `next(it, None)` | Use a unique sentinel for ambiguous data. |
| Generator function | `function* ids() { yield 1 }` | `def ids(): yield 1` | The body runs when iteration starts. |
| Delegate | `yield* xs` | `yield from xs` | For a synchronous generator. |
| Lazy transform | `Iterator.from(xs).map(f)` | `(f(x) for x in xs)` | Parentheses make a generator expression. |
| Collect all | `[...it]` | `list(it)` | A second pass usually gives an empty result. |
| Send a value in | `it.next(value)` | `it.send(value)` | Start the Python generator with `next(it)` before sending a non-None value. |
| Inject exception | `it.throw(err)` | `it.throw(err)` | Raises at the pause point. |
| Request cleanup | `it.return()` | `it.close()` | A generator can release resources in `finally`. |
| Repeat until sentinel | Loop until the returned value matches | `iter(read, "")` | Calls `read()` repeatedly. The sentinel itself is excluded. |
| Reverse lazily | Iterate indices backward | `reversed(xs)` | Requires a reversible object or sequence. |

```python
from itertools import islice

def running_totals(values):
    total = 0
    for value in values:
        total += value
        yield total

stream = running_totals([10, 20, 5, 1])
assert next(stream) == 10
assert list(islice(stream, 2)) == [30, 35]
assert list(stream) == [36]
assert next(stream, "done") == "done"
```

[Back to index](#quick-index)

## 16 Useful standard library tools

The names below use `import collections as c`, `import itertools as it`, `import functools as ft`, `import operator as op`, `import heapq` and `import bisect`. The `itertools` examples return iterators. Wrap with `list(...)` to inspect small, finite results.

| Need | Python | How to use it |
| --- | --- | --- |
| Frequency map | `c.Counter("banana").most_common(2)` | Gives `[('a', 3), ('n', 2)]`. Missing counts read as zero. |
| Automatic buckets | `c.defaultdict(list)` | `groups[k].append(x)` creates the bucket on a missing subscription. `get` alone will not. |
| Queue | `c.deque([1, 2])` | Append at the right and call `popleft()` at the left. |
| Bounded history | `c.deque(maxlen=5)` | Appending at capacity discards an item from the opposite end. |
| Layered settings | `c.ChainMap(cli, env, defaults)` | Lookup checks each mapping in order. Writes go to the first one. |
| Small record | `c.namedtuple("Point", "x y")` | Creates a tuple subclass with named fields. |
| Pair neighbors | `it.pairwise([2, 5, 9])` | Yields `(2, 5)` then `(5, 9)`. |
| Batches | `it.batched(range(5), 2)` | Yields `(0, 1)`, `(2, 3)` and `(4,)` in Python 3.12. |
| Chain inputs | `it.chain(xs, ys)` | Finish the first iterable before starting the next. |
| Flatten lazily | `it.chain.from_iterable(rows)` | Flattens one level. |
| Take a window | `it.islice(stream, 2, 5)` | Skip two, take up to three. Input is consumed. |
| Running values | `it.accumulate([2, 3, 4])` | Yields `2`, `5` and `9`. Supply `op.mul` for products. |
| Pad mismatched inputs | `it.zip_longest(xs, ys, fillvalue=None)` | Continue until the longest input ends. |
| Consecutive groups | `it.groupby(rows, key=op.itemgetter("id"))` | Sort by the same key first for one group per ID. Read each group before advancing. |
| Cartesian product | `it.product("AB", [1, 2])` | Every letter paired with every number. |
| Choose without order | `it.combinations("ABC", 2)` | Produces AB, AC and BC as pairs. |
| Choose with order | `it.permutations("ABC", 2)` | AB and BA are separate pairs. |
| Infinite inputs | `it.count(1), it.cycle("AB"), it.repeat(0)` | Bound consumption with `islice` or a stopping condition. |
| Split one stream | `it.tee(stream, 2)` | A lagging consumer can cause a large buffer. |
| Take initial matches | `it.takewhile(test, xs)` | Stops after consuming the first failing item. |
| Pre-fill arguments | `ft.partial(int, base=16)` | The returned function converts hexadecimal text. |
| Cache results | `@ft.lru_cache(maxsize=128)` | Use on repeatable computations with hashable arguments. `@ft.cache` has no size bound. |
| Adapt an old comparator | `ft.cmp_to_key(compare)` | Pass as `key=` to `sorted` when a two-argument comparator is all you have. |
| Read fields | `op.itemgetter("name"), op.attrgetter("name")` | Ready-made key functions for dictionaries and objects. |
| Top few | `heapq.nlargest(3, xs)` | For a priority queue, use `heappush` and `heappop` on a list. |
| Sorted insertion point | `bisect.bisect_left(xs, x)` | On sorted input, returns the leftmost insertion index. `insort` inserts while preserving order. |

[Back to index](#quick-index)

## 17 Numbers and precision

Use `import math` and `import statistics`. For decimal calculations import `Decimal` from `decimal`. For rational values import `Fraction` from `fractions`.

| Check | JavaScript → result | Python → result | What changes |
| --- | --- | --- | --- |
| Round a tie | `Math.round(2.5)` → `3` | `round(2.5)` → `2` | JS moves exact ties toward positive infinity. Python rounds exact ties to even for built-in numbers. |
| Negative tie | `Math.round(-1.5)` → `-1` | `round(-1.5)` → `-2` | The tie rule matters on both sides of zero. |
| Binary float | `0.1 + 0.2` → `0.30000000000000004` | `0.1 + 0.2` → `0.30000000000000004` | Many decimal fractions have no exact binary representation. |
| Absolute value | `Math.abs(-8)` → `8` | `abs(-8)` → `8` | Python also accepts complex numbers. |
| Floor and ceiling | `[Math.floor(-1.2), Math.ceil(-1.2)]` → `[ -2, -1 ]` | `(math.floor(-1.2), math.ceil(-1.2))` → `(-2, -1)` | Floor moves down, ceiling moves up. |
| Square root | `Math.sqrt(81)` → `9` | `math.sqrt(81)` → `9.0` | `math.isqrt(83)` gives the exact integer floor. |
| NaN check | `Number.isNaN(NaN)` → `true` | `math.isnan(float("nan"))` → `True` | NaN is unequal to itself. |
| Finite check | `Number.isFinite(Infinity)` → `false` | `math.isfinite(float("inf"))` → `False` | Excludes NaN and both infinities. |
| Product | `[2,3,4].reduce((a,x) => a*x, 1)` → `24` | `math.prod([2,3,4])` → `24` | Empty product is 1. |
| Common logarithm | `Math.log10(1000)` → `3` | `math.log10(1000)` → `3.0` | Use `math.log(x)` for natural logarithms. |

| Need | Python | Notes |
| --- | --- | --- |
| Approximate equality | `math.isclose(x, y, rel_tol=1e-9, abs_tol=1e-12)` | Choose tolerances for your data. Absolute tolerance matters near zero. |
| Accurate float sum | `math.fsum(xs)` | Reduces accumulation error. |
| Integer utilities | `math.gcd(12, 18), math.lcm(12, 18)` | Greatest common divisor and least common multiple. |
| Combinatorics | `math.factorial(5), math.comb(5, 2), math.perm(5, 2)` | Returns `120`, `10` and `20` respectively. |
| Constants | `math.pi, math.e, math.tau, math.inf, math.nan` | `tau` is twice π. |
| Statistics | `statistics.mean(xs), statistics.median(xs)` | `statistics.stdev` uses a sample. `pstdev` uses the population. |
| Exact ratio | `Fraction(1, 3) + Fraction(1, 6)` | Produces `Fraction(1, 2)`. |
| Decimal from text | `Decimal("0.10") + Decimal("0.20")` | Produces `Decimal('0.30')`. Decimal arithmetic follows the active precision context. |
| Random index | `random.randrange(len(xs))` | Import `random`. Requires nonempty input. |
| Sample or shuffle | `random.sample(xs, 2)` | Returns a new sample without replacement. `random.shuffle(xs)` changes the list. |

**Choose the rounding rule explicitly.** This example selects half-up for a particular calculation. Passing text to `Decimal` avoids importing an existing float’s approximation.

```python
from decimal import Decimal, ROUND_HALF_UP

amount = Decimal("12.345")
rounded = amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
assert str(rounded) == "12.35"
```

[Back to index](#quick-index)

## 18 Regex and bytes

For patterns use `import re`. Keep the pattern and input the same kind, either text or bytes. Python raw strings keep most regex backslashes readable.

| Task | JavaScript | Python | Watch for |
| --- | --- | --- | --- |
| Compile | `const rx = /\d+/i` | `rx = re.compile(r"\d+", re.I)` | Compiled objects have methods such as `rx.search(s)`. |
| Find anywhere | `/cat/.test(s)` | `bool(re.search(r"cat", s))` | `search` returns a match or `None`. |
| Start only | `/^cat/.test(s)` | `bool(re.match(r"cat", s))` | `match` starts at the beginning of the input. |
| Whole field | `/^[A-Z]{2}[0-9]+$/.test(s)` | `bool(re.fullmatch(r"[A-Z]{2}[0-9]+", s))` | `fullmatch` requires the entire string. |
| First matched text | `s.match(/\d+/)?.[0]` | `m.group(0) if (m := re.search(r"\d+", s)) else None` | Guard a missing match before reading groups. |
| All matches | `s.match(/\d+/g) ?? []` | `re.findall(r"\d+", s)` | Capturing groups change the result shape in Python. |
| Iterate matches | `s.matchAll(/\d+/g)` | `re.finditer(r"\d+", s)` | In Python use `m.span()` to get start and stop. |
| Named group | `/(?<id>[0-9]+)/` | `re.compile(r"(?P<id>[0-9]+)")` | Access with `m.groups.id` in JS or `m["id"]` in Python. |
| Noncapturing group | `/(?:cat\|dog)/` | `re.compile(r"(?:cat\|dog)")` | Group alternatives without adding a captured field. |
| Look ahead | `/\d+(?=ms)/` | `re.compile(r"\d+(?=ms)")` | Match the digits immediately before `ms`. |
| Replace all | `s.replace(/\d+/g, "#")` | `re.sub(r"\d+", "#", s)` | `re.subn` also returns the replacement count. |
| Reuse a group | `s.replace(/(\w+)/g, "[$1]")` | `re.sub(r"(\w+)", r"[\g<1>]", s)` | Replacement string syntax differs. |
| Regex split | `s.split(/[,\s]+/)` | `re.split(r"[,\s]+", s)` | Capturing delimiters can be included in the result. |
| Flags | `/abc/ims` | `re.compile("abc", re.I \| re.M \| re.S)` | Ignore case, multiline anchors, dot matches newline. |
| ASCII character classes | `/[0-9]+/` | `re.compile(r"\d+", re.ASCII)` | Python text regexes default to Unicode for `\d` and `\w`. |
| Literal pattern text | Escape regex metacharacters | `re.escape(s)` | For a pattern fragment. Replacement strings have different rules. |

| Binary task | JavaScript or Node.js | Python | Notes |
| --- | --- | --- | --- |
| Text to bytes | `new TextEncoder().encode(s)` | `s.encode("utf-8")` | Python `bytes` is immutable. |
| Bytes to text | `new TextDecoder("utf-8", {fatal: true}).decode(buf)` | `buf.decode("utf-8")` | These versions raise for malformed data. |
| Mutable bytes | `new Uint8Array([65, 66])` | `bytearray([65, 66])` | Indexing one byte yields an integer. |
| View without a data copy | `buf.subarray(1, 3)` | `memoryview(buf)[1:3]` | The view references its source. |
| Hex text | `Buffer.from(buf).toString("hex")` | `buf.hex()` | Reverse with `bytes.fromhex("4142")`. |
| Base64 | `Buffer.from(buf).toString("base64")` | `base64.b64encode(buf).decode("ascii")` | Import `base64`. Reverse with `base64.b64decode(s)`. |
| Big-endian unsigned integer | `Buffer.from([1, 2]).readUInt16BE(0)` | `int.from_bytes(b"\x01\x02", "big")` | Both produce `258`. Reverse with `(258).to_bytes(2, "big")`. |

[Back to index](#quick-index)

## 19 JSON, dates and time

Use `import json, time`, `from datetime import datetime, date, timedelta, UTC` and `from zoneinfo import ZoneInfo`.

| Task | JavaScript | Python | Watch for |
| --- | --- | --- | --- |
| Parse JSON text | `JSON.parse(s)` | `json.loads(s)` | Arrays become lists, objects become dictionaries and `null` becomes `None`. |
| Serialize JSON text | `JSON.stringify(d)` | `json.dumps(d, allow_nan=False)` | This Python call rejects NaN and infinities. JS serializes those numbers as `null`. |
| Pretty JSON | `JSON.stringify(d, null, 2)` | `json.dumps(d, indent=2, ensure_ascii=False)` | Keep non-ASCII text readable. |
| Compact JSON | `JSON.stringify(d)` | `json.dumps(d, separators=(",", ":"))` | Useful when whitespace matters. |
| JSON stream | Read or write text with a file API | `json.load(f), json.dump(d, f)` | `load` and `dump` take file objects. The versions ending in `s` work with strings. |
| Parse decimal fractions | Use a suitable parser | `json.loads(s, parse_float=Decimal)` | Import `Decimal`. Decide how to serialize it back because the default encoder cannot. |
| Current instant | `new Date()` | `datetime.now(UTC)` | Use timezone-aware values for instants. |
| Current epoch time | `Date.now()` | `time.time()` | JavaScript uses milliseconds here. Python returns seconds. |
| From epoch milliseconds | `new Date(ms)` | `datetime.fromtimestamp(ms / 1000, UTC)` | Dividing by 1,000 avoids a unit error. |
| To epoch milliseconds | `dt.getTime()` | `int(dt.timestamp() * 1000)` | Use an aware datetime. This truncates fractional milliseconds. |
| Parse ISO instant | `new Date("2026-01-02T03:04:05Z")` | `datetime.fromisoformat("2026-01-02T03:04:05Z")` | `Z` signals UTC. |
| ISO output | `dt.toISOString()` | `dt.astimezone(UTC).isoformat(timespec="milliseconds")` | Python uses `+00:00` where JS emits `Z`. |
| Date without time | Commonly an ISO date string | `date.fromisoformat("2026-01-02")` | A Python `date` has no clock or time zone. |
| Parse known format | Typically use a date library | `datetime.strptime("28/12/2026", "%d/%m/%Y")` | Format must match the input. |
| Format fields | Use `Intl.DateTimeFormat` | `dt.strftime("%Y-%m-%d %H:%M:%S")` | `%m` is month and `%M` is minute. |
| Month number | `dt.getUTCMonth() + 1` | `dt.astimezone(UTC).month` | JS month indices start at zero. Python months start at one. |
| Local display | `Intl.DateTimeFormat("en-GB", {timeZone:"Asia/Karachi"}).format(dt)` | `dt.astimezone(ZoneInfo("Asia/Karachi"))` | The Python result is still a datetime. Format it afterward. ZoneInfo needs zone data. |
| Add a duration | `new Date(dt.getTime() + 3600000)` | `dt + timedelta(hours=1)` | For elapsed time across clock changes, do arithmetic in UTC. |
| Measure duration | `performance.now()` | `time.perf_counter()` | Subtract two readings. Milliseconds in JS, seconds in Python. |

**JSON boundary.** Object keys in JSON are strings. Explicitly encode dates, decimals and sets. When numeric identifiers can exceed the JS safe integer range, send them as strings and preserve any leading zeroes.

[Back to index](#quick-index)

## 20 Files, CSV and paths

Python imports for the table are `from pathlib import Path` and `import csv, os, sys, shutil`. The Node.js column uses `node:fs` as `fs` and `node:path` as `path`. Let `p` be a Python `Path` or a JS path string.

| Task | JavaScript | Python | Watch for |
| --- | --- | --- | --- |
| Current folder | `process.cwd()` | `Path.cwd()` | May differ from the script location. |
| Script folder | `import.meta.dirname` | `Path(__file__).resolve().parent` | For a file-backed module. Interactive sessions may lack `__file__`. |
| Join path segments | `path.join("data", "jobs.csv")` | `Path("data") / "jobs.csv"` | The slash here is a path operator. |
| Filename | `path.basename(p)` | `p.name` | `p.stem` omits the final extension. |
| Extension | `path.extname(p)` | `p.suffix` | Use `p.suffixes` for multiple extensions. |
| Parent path | `path.dirname(p)` | `p.parent` | `p.parents[1]` goes up two levels. |
| Exists | `fs.existsSync(p)` | `p.exists()` | Use `p.is_file()` or `p.is_dir()` to check the type. |
| Make directories | `fs.mkdirSync(p, {recursive: true})` | `p.mkdir(parents=True, exist_ok=True)` | Creates missing parents. |
| Read UTF-8 | `fs.readFileSync(p, "utf8")` | `p.read_text(encoding="utf-8")` | Loads the entire file. |
| Write UTF-8 | `fs.writeFileSync(p, s, "utf8")` | `p.write_text(s, encoding="utf-8")` | Replaces existing content. |
| Read bytes | `fs.readFileSync(p)` | `p.read_bytes()` | Write back with `p.write_bytes(buf)`. |
| Open a stream | `fs.createReadStream(p)` | `with p.open(encoding="utf-8") as f:` | Iterate `for line in f:` inside. Python closes it on exit. |
| List entries | `fs.readdirSync(p)` | `list(p.iterdir())` | Python returns paths. Sort when order matters. |
| Find matching files | `fs.globSync("**/*.csv")` | `sorted(Path.cwd().rglob("*.csv"))` | `glob("*.csv")` limits the search to the current level. |
| Copy a file | `fs.copyFileSync(src, dst)` | `shutil.copy2(src, dst)` | Python attempts to retain metadata. |
| Rename or move | `fs.renameSync(src, dst)` | `src.rename(dst)` | Existing destination behavior depends on platform. |
| Environment variable | `process.env.APP_MODE ?? "dev"` | `os.getenv("APP_MODE", "dev")` | Environment values are strings. |
| Command arguments | `process.argv.slice(2)` | `sys.argv[1:]` | Use `argparse` for named options and help. |
| Read a line | `await rl.question("Name? ")` | `input("Name? ")` | Python returns text without the trailing newline. |

**File modes** — `r` reads, `w` replaces, `a` appends and `x` creates only if absent. Add `b` for binary or `+` for both reading and writing.

**CSV round trip in a temporary folder.** `newline=""` lets the CSV module handle line endings. Quoted fields can contain commas.

```python
import csv
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "jobs.csv"
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["id", "label"])
        writer.writeheader()
        writer.writerow({"id": "0007", "label": "Daily, morning"})
    with path.open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    assert rows == [{"id": "0007", "label": "Daily, morning"}]
```

[Back to index](#quick-index)

## 21 Classes and protocols

| Task | JavaScript | Python | Watch for |
| --- | --- | --- | --- |
| Class declaration | `class User {}` | `class User: pass` | Use capitalized class names. |
| Initialize instance | `constructor(name) { this.name = name }` | `def __init__(self, name): self.name = name` | `__new__` creates an instance. `__init__` initializes it and must return `None`. |
| Instance method | `greet() { return this.name }` | `def greet(self): return self.name` | `user.greet` is a bound method and remembers the instance. |
| Class attribute | `static kind = "user"` | `kind = "user"` | Put it in the class body. Mutable class attributes are shared. |
| Static method | `static parse(s) {}` | `@staticmethod` above `def parse(s):` | No instance or class is supplied automatically. |
| Alternate constructor | `static fromRow(row) { return new this(row.name) }` | `@classmethod` above `def from_row(cls, row):` | Return `cls(row["name"])` so subclasses can inherit the constructor. |
| Inherit | `class Admin extends User {}` | `class Admin(User): pass` | Python can inherit from multiple bases. |
| Parent initialization | `super(name)` | `super().__init__(name)` | `super()` follows the method resolution order. |
| Read-only property | `get label() { return this.name }` | `@property` above `def label(self):` | Access as `user.label`. |
| Setter | `set label(v) { this.name = v }` | `@label.setter` above `def label(self, v):` | A property can validate writes. |
| Private member | `#token` | `_token` | A leading underscore signals internal use. `__token` triggers name mangling, without enforcing privacy. |
| Dynamic attribute | `obj[key]` | `getattr(obj, key, default)` | For dictionary data use `d.get(key, default)`. |
| Set or remove attribute | `obj[key] = v` | `setattr(obj, key, v)` | Use `delattr(obj, key)` to remove. |
| Check attribute | `key in obj` | `hasattr(obj, key)` | Python may execute a property getter during lookup. |
| Subclass test | `Child.prototype instanceof Parent` | `issubclass(Child, Parent)` | Python also returns true when both classes are identical. |
| Restrict instance fields | No exact match | `__slots__ = ("id", "name")` | Can prevent new instance attributes in classes without an instance dictionary. |
| Abstract base class | Convention or TypeScript abstract class | Inherit `abc.ABC` and mark methods with `@abc.abstractmethod` | A subclass must implement abstract methods before instantiation. |
| Enumeration | `Object.freeze({OK: "ok"})` | `class Status(StrEnum): OK = "ok"` | Import `StrEnum` from `enum`. `Status.OK.value` gives the underlying string. |

**Data records.** `@dataclass` generates an initializer, readable representation and value equality by default. `field(default_factory=list)` supplies an independent list per instance.

```python
from dataclasses import dataclass, field

@dataclass(slots=True)
class Job:
    name: str
    attempts: list[int] = field(default_factory=list)

    @property
    def last_code(self) -> int | None:
        return self.attempts[-1] if self.attempts else None

first, second = Job("sync"), Job("export")
first.attempts.append(200)
assert first.last_code == 200 and second.last_code is None
```

### Special methods

Python looks up special methods on the type for many built-in operations. Implement the methods that describe the object’s behavior. Call the familiar operation from application code.

| Operation | Python method or protocol | Purpose |
| --- | --- | --- |
| `str(x)`, `repr(x)`, `format(x, spec)` | `__str__`, `__repr__`, `__format__` | Human-readable text, developer representation and formatting. |
| `bool(x)` | `__bool__`, otherwise `__len__` | An object with neither is normally truthy. |
| `len(x)`, `item in x` | `__len__`, `__contains__` | Membership can fall back to iteration. |
| `x[i]`, `x[i] = v`, `del x[i]` | `__getitem__`, `__setitem__`, `__delitem__` | A slice can arrive as a `slice` object. |
| `iter(x)`, `next(it)` | `__iter__`, `__next__` | At exhaustion, an iterator raises `StopIteration`. |
| `x(...)` | `__call__` | Make an instance callable. |
| `x == y`, `x < y` | `__eq__`, `__lt__` | Other comparisons include `__ne__`, `__le__`, `__gt__` and `__ge__`. |
| `hash(x)` | `__hash__` | Equal hashable objects must have equal hashes. Keys need a stable hash. |
| `x + y`, `x += y` | `__add__`, `__radd__`, `__iadd__` | Normal, reflected and in-place addition. Return `NotImplemented` for unsupported operand types. |
| `x @ y`, `x // y`, `x ** y` | `__matmul__`, `__floordiv__`, `__pow__` | Custom arithmetic. |
| `x.attr` | `__getattribute__`, `__getattr__` | The latter can supply missing attributes after ordinary lookup fails. |
| Managed field | `__get__`, `__set__`, `__delete__` | Descriptor hooks behind properties and other managed attributes. |
| `with x:` | `__enter__`, `__exit__` | Setup and cleanup. A truthy exit result suppresses a pending exception. |
| `await x`, `async for`, `async with` | `__await__`, `__aiter__`, `__anext__`, `__aenter__`, `__aexit__` | Asynchronous protocols. |

[Back to index](#quick-index)

## 22 Decorators and context managers

| Python pattern | Familiar idea | When it helps |
| --- | --- | --- |
| `@trace` above `def work(...):` | `work = trace(work)` | Wrap behavior once at definition time. |
| `@outer` above `@inner` | `work = outer(inner(work))` | The decorator nearest the function is applied first. |
| `@retry(3)` | `work = retry(3)(work)` | A factory returns the actual decorator. |
| `@functools.wraps(fn)` | Copy function metadata | Preserve the original name, documentation and `__wrapped__` link. |
| `@functools.cached_property` | Lazy computed property | Stores the first computed value on instances with a writable `__dict__`. |
| `with resource() as r:` | Acquire, use and release in `try/finally` | Cleanup runs on ordinary exit, return and exceptions after successful entry. |
| `with a() as x, b() as y:` | Nested cleanup | Enter left to right and exit in reverse order. |
| `@contextlib.contextmanager` | Generator with setup and teardown | Yield once. Put required cleanup in `finally`. |
| `contextlib.ExitStack()` | A stack of cleanup callbacks | Manage a dynamic number of resources. |
| `contextlib.suppress(FileNotFoundError)` | Catch one expected failure | Keep the block narrow so unrelated problems are visible. |
| `contextlib.nullcontext(value)` | A no-op context manager | Useful when the caller supplies an already-open resource. |

**A decorator that counts calls**

```python
from functools import wraps

def counted(fn):
    calls = 0

    @wraps(fn)
    def wrapper(*args, **kwargs):
        nonlocal calls
        calls += 1
        return calls, fn(*args, **kwargs)

    return wrapper

@counted
def double(x):
    return x * 2

assert double(3) == (1, 6)
assert double(4) == (2, 8)
assert double.__name__ == "double"
```

**A context manager that cleans up even on failure**

```python
from contextlib import contextmanager

events = []

@contextmanager
def record_step(name):
    events.append(f"start {name}")
    try:
        yield
    finally:
        events.append(f"end {name}")

with record_step("import"):
    events.append("read")
assert events == ["start import", "read", "end import"]
```

[Back to index](#quick-index)

## 23 Pattern matching

Use `match` to branch on shape as well as value. Python tries cases in order and runs the first match whose guard succeeds. JavaScript’s usual equivalents are `switch`, guards, destructuring and property checks.

| Intent | Python case header | Meaning |
| --- | --- | --- |
| Literal | `case 200:` | Compare with a fixed value. |
| Alternatives | `case 401 \| 403:` | Accept either status. Each alternative must bind the same names. |
| Singleton | `case None:` | Matches the singleton by identity. |
| Sequence | `case [first, *rest]:` | Accept a nonempty matching sequence. Text and bytes are excluded from sequence patterns. |
| Mapping | `case {"id": uid}:` | Require the key and bind its value. Extra keys are allowed. |
| Capture remaining keys | `case {"id": uid, **extra}:` | Store other fields in a new dictionary. |
| Class pattern | `case Point(x=a, y=b):` | Check the class and match attributes. |
| Type and capture | `case str() as name:` | Match a string and bind the complete value. |
| Guard | `case int() as n if n > 0:` | Check the condition after matching. Booleans are also instances of `int`. |
| Named constant | `case Status.OK:` | Use a qualified name to compare against a value. |
| Capture | `case value:` | A bare name binds any subject. It can hide later cases. |
| Fallback | `case _:` | Wildcard. Place the unguarded default last. |

```python
def classify(event):
    match event:
        case {"status": 200, "data": list() as rows}:
            return f"{len(rows)} rows"
        case {"status": 429 | 503}:
            return "retry"
        case {"status": int() as code} if 400 <= code < 500:
            return "check request"
        case _:
            return "unknown"

assert classify({"status": 200, "data": [1, 2]}) == "2 rows"
assert classify({"status": 429}) == "retry"
assert classify({"status": 404}) == "check request"
```

[Back to index](#quick-index)

## 24 Exceptions and cleanup

| Task | JavaScript | Python | Watch for |
| --- | --- | --- | --- |
| Raise | `throw new Error("bad input")` | `raise ValueError("bad input")` | Python requires an exception class or instance. |
| Handle a failure | `catch (err)` | `except ValueError as err:` | Catch the narrowest expected exception. |
| Several possible types | Inspect the error in `catch` | `except (TypeError, ValueError) as err:` | A tuple catches either type. |
| Ordinary unexpected errors | `catch (err)` | `except Exception as err:` | Avoid swallowing failures. `KeyboardInterrupt` and `SystemExit` bypass this handler. |
| Re-raise current exception | `throw err` | `raise` | Inside a handler, bare `raise` keeps the original traceback. |
| Attach a cause | `throw new Error("bad row", {cause: err})` | `raise ValueError("bad row") from err` | Keeps the reason accessible in the traceback. |
| Hide implicit context | No direct equivalent | `raise ValueError("bad row") from None` | Use only when the original context adds no useful information. |
| Success path | Code after a successful operation | `else:` | Runs if the `try` body completes normally without an early exit. |
| Cleanup | `finally { close() }` | `finally: close()` | A return in `finally` can discard a pending exception. |
| Custom exception | `class InvalidRow extends Error {}` | `class InvalidRow(ValueError): pass` | Inherit from a meaningful exception type. |
| Multiple failures | `new AggregateError(errors, "batch")` | `ExceptionGroup("batch", errors)` | Group ordinary exceptions. Use `except* ValueError as group:` for matching subgroups. |
| Internal invariant | `assert.ok(n >= 0)` | `assert n >= 0, "negative"` | Python’s `-O` can remove assertions. Validate real input explicitly. |

| Exception | Likely cause | First thing to inspect |
| --- | --- | --- |
| `NameError` or `UnboundLocalError` | Unknown name or local read before assignment | Spelling, imports and local rebinding. |
| `AttributeError` | An object lacks an attribute | Check `type(x)`. A dict field needs a key lookup. |
| `TypeError` | An operation or call received the wrong type or arguments | Inspect operand types and the function signature. |
| `ValueError` | A suitable type holds an invalid value | Inspect `repr(value)` for blanks or unexpected characters. |
| `KeyError` or `IndexError` | Missing key or out-of-range position | Check membership, sequence size and the input shape. |
| `ModuleNotFoundError` | Import cannot be resolved | Compare the interpreter and the environment where the package was installed. |
| `OSError` and subclasses | A path, permission or I/O operation failed | Check the full path, current directory and OS error. |
| `SyntaxError` or `IndentationError` | Python could not parse the file | Check colons, balanced delimiters and indentation on nearby lines. |
| `RuntimeError` or `RecursionError` | Invalid execution state or excessive nesting | Read the final message and identify repeated stack frames. |

```python
def parse_count(text):
    try:
        value = int(text)
    except (TypeError, ValueError) as exc:
        raise ValueError("count must be an integer") from exc
    else:
        if value < 0:
            raise ValueError("count must be nonnegative")
        return value

assert parse_count("0") == 0
try:
    parse_count("bad")
except ValueError as exc:
    assert isinstance(exc.__cause__, ValueError)
```

[Back to index](#quick-index)

## 25 Async and concurrency

**The startup difference matters.** Calling a JavaScript async function starts its body and returns a Promise. Calling an ordinary Python `async def` function creates a coroutine. Its body starts when it is awaited or scheduled. The table assumes `import asyncio`.

| Task | JavaScript | Python | Watch for |
| --- | --- | --- | --- |
| Declare | `async function load(id) {}` | `async def load(id_): ...` | An `async def` containing `yield` instead defines an async generator. |
| Wait for a result | `const x = await load(id)` | `x = await load(id_)` | Inside Python scripts, use `await` within an async function. |
| Start an async script | `await main()` | `asyncio.run(main())` | JS allows top-level await in modules. Inside an existing Python event loop, await directly. |
| Schedule now | `const promise = load(id)` | `task = asyncio.create_task(load(id_))` | Keep a reference and observe the task’s eventual result or exception. |
| Wait in input order | `await Promise.all([a(), b()])` | `await asyncio.gather(a(), b())` | The first failure propagates. Siblings are generally left running. |
| Collect outcomes | `await Promise.allSettled([a(), b()])` | `await asyncio.gather(a(), b(), return_exceptions=True)` | Python returns values or exception objects. JS returns status records. |
| First completion | `await Promise.race(promises)` | `await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)` | Pass tasks or futures. Python returns done and pending sets. Handle pending work explicitly. |
| Completion order | Track each settling promise | `for future in asyncio.as_completed(tasks):` | In Python 3.12, use `await future` in the loop body. |
| Related child tasks | Coordinate promises and cancellation | `async with asyncio.TaskGroup() as group:` | Use `group.create_task(...)`. A non-cancellation failure cancels siblings and errors can be grouped. |
| Delay | `await new Promise(r => setTimeout(r, 500))` | `await asyncio.sleep(0.5)` | Milliseconds versus seconds. `time.sleep` would block the event loop. |
| Timeout | Abort signal or timer, depending on API | `async with asyncio.timeout(5):` | Catch `TimeoutError` outside the block. |
| Cancel | `controller.abort()` | `task.cancel()` | Both require cooperative handling. Clean up and propagate `CancelledError` in Python. |
| Async iteration | `for await (const x of stream)` | `async for x in stream:` | Use `aiter(stream)` and `await anext(it, default)` for manual iteration. |
| Async cleanup | Await cleanup in `finally` | `async with resource() as r:` | Entry and exit may suspend. |
| Limit concurrent operations | Worker pool or limiter | `limit = asyncio.Semaphore(5)` | Use `async with limit:` around the constrained operation. |
| Offload blocking I/O | Worker or asynchronous API | `await asyncio.to_thread(read_file, path)` | Useful for a synchronous I/O function in async code. |
| CPU-heavy work | Worker threads or processes | `concurrent.futures.ProcessPoolExecutor()` | Use picklable functions and data. Guard process startup in the main module. |

**Run two operations and collect results in input order**

```python
import asyncio

async def lookup(job_id):
    await asyncio.sleep(0)
    return {"id": job_id, "ok": True}

async def main():
    async with asyncio.timeout(2):
        async with asyncio.TaskGroup() as group:
            tasks = [group.create_task(lookup(i)) for i in (7, 3)]
    return [task.result() for task in tasks]

if __name__ == "__main__":
    result = asyncio.run(main())
    assert [row["id"] for row in result] == [7, 3]
```

[Back to index](#quick-index)

## 26 Type hints

Python annotations guide editors and type checkers. They do not automatically validate external data. This table uses **TypeScript** where plain JavaScript has no type notation. Import `Callable`, `Iterable`, `Iterator`, `Mapping` and `Sequence` from `collections.abc`. Import `Any`, `Final`, `Literal`, `Never`, `NotRequired`, `Protocol`, `Self`, `TypedDict` and `cast` from `typing`.

| Intent | TypeScript | Python 3.12 | Details |
| --- | --- | --- | --- |
| Text, flags, numbers | `string, boolean, number` | `str, bool, int, float` | Choose the numeric type that fits your data. |
| Variable | `let count: number = 0` | `count: int = 0` | The annotation alone does not convert a value. |
| List | `string[]` | `list[str]` | Use `Sequence[str]` if you only need sequence reads. |
| Dictionary | `Record<string, number>` | `dict[str, int]` | Use `Mapping[str, int]` for a read-oriented interface. |
| Set | `Set<string>` | `set[str]` | `frozenset[str]` is immutable. |
| Pair | `[string, number]` | `tuple[str, int]` | `tuple[int, ...]` accepts any number of integers. |
| Union | `string \| number` | `str \| int` | Combine possible types with `\|`. |
| Nullable | `string \| null` | `str \| None` | A nullable parameter is still required unless it has a default. |
| Optional parameter | `name?: string` | `name: str \| None = None` | Python uses a default for omission. |
| Function result | `(x: number) => string` | `Callable[[int], str]` | A function accepting one integer and returning text. |
| No meaningful result | `void` | `None` | Annotate a procedure with `-> None`. |
| Never returns | `never` | `Never` | For a function that always raises or exits. |
| Unknown input | `unknown` | `object` | Narrow with checks such as `isinstance` before using specific operations. |
| Disable type checks locally | `any` | `Any` | Use sparingly because it can conceal mistakes. |
| Allowed constants | `"ok" \| "error"` | `Literal["ok", "error"]` | The checker can flag other strings. |
| Constant binding | `const LIMIT = 3` | `LIMIT: Final = 3` | Type checkers can flag reassignment. |
| Type alias | `type Id = string \| number` | `type Id = str \| int` | This Python syntax requires 3.12 or newer. |
| Generic function | `function first<T>(xs: T[]): T { return xs[0] }` | `def first[T](xs: Sequence[T]) -> T: return xs[0]` | The generic parameter ties input and output types. |
| Async function result | `Promise<number>` | `async def total() -> int: ...` | Annotate the value produced after awaiting. |
| Lazy output | `Iterable<number>` | `Iterable[int]` | Use `Iterator[int]` if callers can invoke `next`. |
| Returns this type | `this` | `Self` | Useful on chainable methods and alternative constructors. |
| Type assertion | `value as User` | `cast(User, value)` | No runtime conversion or validation. |

**Dictionary shape and structural typing.** `TypedDict` describes keys. `Protocol` describes the behavior a caller needs. The implementing class can be independent.

```python
from typing import NotRequired, Protocol, TypedDict

class Event(TypedDict):
    id: int
    note: NotRequired[str | None]

class Sink(Protocol):
    def send(self, event: Event) -> str: ...

class TextSink:
    def send(self, event: Event) -> str:
        return f"event-{event['id']}"

def publish(target: Sink, event: Event) -> str:
    return target.send(event)

assert publish(TextSink(), {"id": 7}) == "event-7"
```

[Back to index](#quick-index)

## 27 Modules and environments

### Imports and project files

| Task | JavaScript | Python | Watch for |
| --- | --- | --- | --- |
| Module namespace | `import * as math from "./math.js"` | `import math` | Use `math.sqrt(9)` in Python. |
| Named import | `import {sqrt} from "./math.js"` | `from math import sqrt` | Binds `sqrt` locally. |
| Alias | `import {sqrt as root} from "./math.js"` | `from math import sqrt as root` | Use `import module as alias` for a whole module. |
| Local module | `import {run} from "./jobs.js"` | `from jobs import run` | Python imports omit the `.py` suffix. |
| Relative package import | `import {run} from "./jobs.js"` | `from .jobs import run` | Run within a package context, for example `python -m app.main`. |
| Dynamic import | `await import(name)` | `importlib.import_module(name)` | Import `importlib`. Use a known module name. |
| Export | `export function run() {}` | `def run(): ...` | Use an explicit import for a module name. `__all__` controls star imports. |
| Default export | `export default run` | Import a named symbol explicitly | Python has no designated default export. |
| Entry point | `if (import.meta.main) main()` | `if __name__ == "__main__": main()` | Protect script-only work when a module is imported. |
| Project metadata | `package.json` | `pyproject.toml` | Project details, dependencies, build configuration and tool settings. |
| Dependency isolation | `node_modules` | `.venv` | A virtual environment isolates the Python interpreter environment and installed packages. |
| Package directory | Modules within a package | `app/__init__.py` | A regular package has this file. Namespace packages can omit it. |
| Run a module | `node app.js` | `python -m app.main` | The Python command resolves a module on the import path. |

### Terminal commands

Run these from your project folder. Use the interpreter that points to Python 3.12 for this sheet. After activation, `python -m pip` targets that environment.

| Goal | Command | Notes |
| --- | --- | --- |
| Check Python | `python --version` | Try `python3 --version` on macOS or Linux, or `py -3.12 --version` on Windows. |
| Create on macOS or Linux | `python3.12 -m venv .venv` | Use `python3` when it points to the desired version. |
| Activate in bash or zsh | `source .venv/bin/activate` | Applies to the current shell. |
| Create on Windows | `py -3.12 -m venv .venv` | With the Python launcher installed. |
| Activate in PowerShell | `.\.venv\Scripts\Activate.ps1` | You can also call `.\.venv\Scripts\python.exe` directly. |
| Activate in Windows CMD | `.venv\Scripts\activate.bat` | Run from the project directory. |
| Verify interpreter | `python -c "import sys; print(sys.executable)"` | Check this first when an installed package cannot be imported. |
| Interactive shell | `python` | Use `exit()` to leave the standard interactive session. |
| Show package tools | `python -m pip --version` | Shows the pip location and Python version. |
| Install a dependency | `python -m pip install requests` | Example third-party package. The standalone programs here use the standard library. |
| Install project dependencies | `python -m pip install -r requirements.txt` | Reads the supplied requirements file. |
| Install local project for editing | `python -m pip install -e .` | Requires an installable project. |
| List installed packages | `python -m pip list` | Use `python -m pip show requests` for package details. |
| Capture an environment | `python -m pip freeze > requirements-snapshot.txt` | A snapshot of installed distributions. Review before sharing or reusing it. |
| Check dependency consistency | `python -m pip check` | Checks installed package requirements. |
| Run tests | `python -m unittest discover -v` | Uses the built-in test runner. |
| Inspect a module | `python -m pydoc itertools` | Works offline for installed modules. |
| Leave the environment | `deactivate` | Only needed after activation. |

**Naming convention.** Python usually uses `snake_case` for functions, variables and modules, `PascalCase` for classes, and `UPPER_CASE` for constants. Avoid naming your script `json.py`, `typing.py` or `asyncio.py` because it can hide the standard module.

[Back to index](#quick-index)

## 28 Testing and debugging

| Task | JavaScript | Python | Watch for |
| --- | --- | --- | --- |
| Inspect nested data | `console.dir(d, {depth: null})` | `pprint.pp(d)` | Import `pprint`. |
| Inspect value and name | `console.log({count})` | `print(f"{count=}")` | Shows the expression and its representation. |
| Pause execution | `debugger` | `breakpoint()` | In the default Python debugger use `n` for next, `s` for step, `p x` to print and `c` to continue. |
| Inspect attributes | `Object.getOwnPropertyNames(obj)` | `dir(obj)` | Python lists discoverable names, including inherited names. |
| Inspect instance fields | `Object.keys(obj)` | `vars(obj)` | Python normally returns the instance dictionary. Slotted objects may lack one. |
| Function signature | Editor or documentation | `inspect.signature(fn)` | Import `inspect`. |
| Help | Editor or documentation | `help(str.split)` | Use `help` in the interactive shell. |
| Callable check | `typeof f === "function"` | `callable(f)` | The given arguments can still be invalid. |
| Inspect namespace | DevTools scope panel | `locals(), globals()` | Read these mappings for diagnostics. |
| Structured logs | `console.info("rows", n)` | `logger.info("rows=%d", n)` | Create `logger = logging.getLogger(__name__)` after importing `logging`. |
| Exception trace | `console.error(err.stack)` | `logger.exception("Import failed")` | Call inside an exception handler. |
| Simple equality test | `assert.deepStrictEqual(actual, expected)` | `self.assertEqual(actual, expected)` | Inside a `unittest.TestCase` method. Cross-type equality rules differ. |
| Exception test | `assert.throws(() => f(), TypeError)` | `with self.assertRaises(TypeError):` | Call `f()` inside the Python block. |
| Test double | `mock.fn()` | `unittest.mock.Mock()` | Import `unittest.mock`. Patch where the code looks up a name. |
| Quick timing | `performance.now()` | `time.perf_counter()` | Use `timeit.repeat` for repeated microbenchmarks. |

**Read a Python traceback from the bottom.** Start with the exception name and message. Move upward to the nearest relevant frame in your code. Check the values entering that operation.

```python
import unittest

def parse_id(text):
    if not text.isascii() or not text.isdecimal():
        raise ValueError("expected ASCII digits")
    return text

class IdTests(unittest.TestCase):
    def test_leading_zeroes(self):
        self.assertEqual(parse_id("0007"), "0007")

    def test_rejects_mixed_input(self):
        with self.assertRaises(ValueError):
            parse_id("7x")

if __name__ == "__main__":
    unittest.main()
```

[Back to index](#quick-index)

## 29 Practical recipes

### Translate a web API request

Use `import json`, `from urllib.request import Request, urlopen` and `from urllib.parse import urlencode, quote`. These Python calls are synchronous.

| Task | JavaScript | Python | Behavior |
| --- | --- | --- | --- |
| Query parameters | `new URLSearchParams(params).toString()` | `urlencode(params, doseq=True)` | Python can emit repeated keys for a list value. |
| Escape a path component | `encodeURIComponent(segment)` | `quote(segment, safe="")` | Encodes embedded slashes too. |
| GET request | `const res = await fetch(url)` | `with urlopen(url, timeout=5) as res:` | `urlopen` blocks. Supply a timeout for blocking operations. |
| Read JSON | `await res.json()` | `json.load(res)` | Read while the response is open. |
| HTTP status | `res.status` | `res.status` | Fetch normally resolves on HTTP errors. `urlopen` normally raises `HTTPError` for 4xx and 5xx. |
| Response header | `res.headers.get("Content-Type")` | `res.headers.get("Content-Type")` | Returns the header or a missing value. |
| JSON body | `JSON.stringify(payload)` | `json.dumps(payload, allow_nan=False).encode("utf-8")` | Set the content type to `application/json`. |
| Handle client failures | Check `res.ok` and catch rejections | Catch `HTTPError` before `URLError` from `urllib.error` | JSON parsing can separately raise `json.JSONDecodeError`. |

**Build and inspect a POST request offline.** The example constructs a request and checks the payload without sending data. To send it from a synchronous application, use `with urlopen(request, timeout=5) as response:` and read inside the block.

```python
import json
from urllib.request import Request, urlopen

payload = {"job": "daily", "limit": 0}
request = Request(
    "https://example.com/jobs",
    data=json.dumps(payload, allow_nan=False).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST",
)
assert request.get_method() == "POST"
assert json.loads(request.data)["limit"] == 0
```

### Group records and total each group

Use `defaultdict(list)` when you need the original rows in each bucket. For totals alone, `defaultdict(int)` lets you add directly. This version retains the identifiers as strings and the amounts as whole units.

```python
from collections import defaultdict

rows = [
    {"id": "0007", "status": "paid", "amount": 120},
    {"id": "0008", "status": "open", "amount": 80},
    {"id": "0009", "status": "paid", "amount": 30},
]
groups = defaultdict(list)
for row in rows:
    groups[row["status"]].append(row)

totals = {
    status: sum(row["amount"] for row in group)
    for status, group in groups.items()
}
assert totals == {"paid": 150, "open": 80}
assert groups["paid"][0]["id"] == "0007"
```

### Deduplicate by ID and preserve a deliberate order

```python
rows = [{"id": 1, "n": 5}, {"id": 2, "n": 8}, {"id": 1, "n": 9}]
first_by_id = {}
for row in rows:
    first_by_id.setdefault(row["id"], row)

last_by_id = {row["id"]: row for row in rows}
assert [r["n"] for r in first_by_id.values()] == [5, 8]
assert [r["n"] for r in last_by_id.values()] == [9, 8]
```

Replacing a value leaves its key at the original position. To order by last occurrence, remove the old key before inserting the replacement.

### Query a local database

SQLite comes with most Python distributions. The example uses an in-memory database. The `?` placeholders take separate parameters. The connection’s `with` block manages the transaction, and `closing` closes the connection.

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as db:
    with db:
        db.execute("CREATE TABLE jobs (id TEXT PRIMARY KEY, status TEXT)")
        db.executemany(
            "INSERT INTO jobs VALUES (?, ?)",
            [("0007", "paid"), ("0008", "open")],
        )
    rows = db.execute(
        "SELECT id FROM jobs WHERE status = ? ORDER BY id", ("paid",)
    ).fetchall()
    assert rows == [("0007",)]
```

### Fix common porting mistakes

| Symptom | Cause | Python fix |
| --- | --- | --- |
| `AttributeError` after sorting | Assigned the result of `xs.sort()` to `xs` | Use `xs.sort()` on its own or `ys = sorted(xs)`. |
| A valid zero becomes the default | Translated `??` as `or` | Use `x if x is not None else default`. |
| All nested rows change together | Repeated one mutable row with `*` | Create each list in a comprehension. |
| An object carries values from a previous call | Used `items=[]` as a default argument | Use `None` and create the list inside the function. |
| The second loop has no rows | A generator or `map` iterator was exhausted | Recreate it or store a list if the input fits in memory. |
| A match case accepts everything | A bare case name captures a value | Use a literal, a qualified constant or a guard. |
| A callback always sees the final index | The closure reads the loop variable later | Use `lambda i=i: i` or `functools.partial`. |
| An async call appears to do nothing | A coroutine was created without being run | Await it or schedule a task and observe its result. |
| An import works in one terminal only | The package belongs to another interpreter | Compare `sys.executable` with `python -m pip --version`. |
| A date is thousands of years off | Milliseconds were read as seconds | Convert epoch milliseconds with `datetime.fromtimestamp(ms / 1000, UTC)`. |

[Back to index](#quick-index)

## 30 Keywords and built-ins

### Python 3.12 keyword index

| Family | Spellings | Purpose |
| --- | --- | --- |
| Singletons | `True`, `False`, `None` | Boolean values and absence. |
| Logical tests | `and`, `or`, `not`, `is`, `in` | Short-circuit logic, identity and membership. |
| Branching | `if`, `elif`, `else` | Conditional statements and expressions. `else` also occurs on loops and `try`. |
| Loops | `for`, `while`, `break`, `continue` | Iteration and early control flow. |
| Definitions | `class`, `def`, `lambda`, `return`, `yield` | Classes, functions, results and generators. |
| Names and scope | `global`, `nonlocal`, `del` | Rebinding and deletion. |
| Exceptions | `try`, `except`, `finally`, `raise`, `assert` | Error handling, cleanup and invariants. |
| Imports and contexts | `import`, `from`, `as`, `with` | Imports, aliases, binding and managed resources. `from` also appears in `yield from` and `raise … from`. |
| Async operations | `async`, `await` | Coroutines, async iteration and async contexts. |
| Empty statement | `pass` | A syntactically required statement with no effect. |
| Contextual keywords | `match`, `case`, `_`, `type` | Special in patterns or type aliases. Elsewhere they can be ordinary names. |

### Built-in functions and constructors by job

Use these names without imports in a normal Python session. The groups cover the Python 3.12 built-in functions reference. Some names are classes that also act as constructors.

| Job | Built-ins | Useful distinction |
| --- | --- | --- |
| Numbers | `int`, `float`, `complex`, `bool`, `abs`, `divmod`, `pow`, `round` | `divmod` returns quotient and remainder together. |
| Bases and characters | `bin`, `oct`, `hex`, `chr`, `ord` | The base functions include a prefix. `format(n, "x")` omits it. |
| Text and output | `str`, `repr`, `ascii`, `format`, `print`, `input` | `ascii` escapes non-ASCII characters in the representation. |
| Binary objects | `bytes`, `bytearray`, `memoryview` | Immutable bytes, mutable bytes and shared buffer views. |
| Containers | `list`, `tuple`, `dict`, `set`, `frozenset`, `range`, `slice` | `range` represents a progression without building a list. |
| Aggregation | `len`, `min`, `max`, `sum`, `all`, `any`, `sorted` | `sorted` returns a new list. `all` and `any` can stop early. |
| Iteration | `iter`, `next`, `enumerate`, `zip`, `map`, `filter`, `reversed`, `aiter`, `anext` | The final two work with async iterators. |
| Types and identity | `object`, `type`, `id`, `hash`, `isinstance`, `issubclass`, `callable` | `id` identifies an object during its lifetime. `hash` is unsuitable as a persistent record ID. |
| Attributes | `getattr`, `setattr`, `delattr`, `hasattr`, `dir`, `vars` | Use attributes for objects and keys for dictionaries. |
| Classes | `property`, `classmethod`, `staticmethod`, `super` | Support managed attributes, method binding and inheritance. |
| Runtime tools | `locals`, `globals`, `help`, `breakpoint`, `open` | Inspect namespaces, consult docs, debug and open files. |
| Dynamic code and imports | `compile`, `eval`, `exec`, `__import__` | `eval` evaluates an expression and `exec` runs statements. Keep untrusted input out of both. Parse JSON with `json.loads` and use `importlib` for dynamic imports. |

### Reference links

| Topic | Official documentation |
| --- | --- |
| Operators and precedence | [Python expressions](https://docs.python.org/3.12/reference/expressions.html#operator-precedence) · [MDN JavaScript precedence](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Operator_precedence) |
| Values and conversion | [Python built-in types](https://docs.python.org/3.12/library/stdtypes.html) · [Built-in functions](https://docs.python.org/3.12/library/functions.html) · [MDN equality](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Equality_comparisons_and_sameness) |
| Language syntax | [Keywords](https://docs.python.org/3.12/reference/lexical_analysis.html#keywords) · [Compound statements](https://docs.python.org/3.12/reference/compound_stmts.html) · [Special methods](https://docs.python.org/3.12/reference/datamodel.html#special-method-names) |
| Working with data | [collections](https://docs.python.org/3.12/library/collections.html) · [itertools](https://docs.python.org/3.12/library/itertools.html) · [decimal](https://docs.python.org/3.12/library/decimal.html) · [re](https://docs.python.org/3.12/library/re.html) · [json](https://docs.python.org/3.12/library/json.html) · [datetime](https://docs.python.org/3.12/library/datetime.html) |
| Classes and tooling | [Data classes](https://docs.python.org/3.12/library/dataclasses.html) · [Typing](https://docs.python.org/3.12/library/typing.html) · [Virtual environments](https://docs.python.org/3.12/library/venv.html) · [Node.js modules](https://nodejs.org/api/esm.html) |
| Async and resources | [asyncio tasks](https://docs.python.org/3.12/library/asyncio-task.html) · [MDN async functions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function) · [contextlib](https://docs.python.org/3.12/library/contextlib.html) |
| Files and services | [pathlib](https://docs.python.org/3.12/library/pathlib.html) · [urllib.request](https://docs.python.org/3.12/library/urllib.request.html) · [sqlite3](https://docs.python.org/3.12/library/sqlite3.html) |

[Back to index](#quick-index)
