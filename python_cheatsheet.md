# Python cheat sheet

## Strings

```python
s = "hello world"
len(s)            # -> 11
s[0], s[-1]       # -> ('h', 'd')
s[0:5]            # -> 'hello'      slice [start, end)
s[6:]             # -> 'world'
s[::-1]           # -> 'dlrow olleh' reverse
```

### What `[]` and `a:b` mean

Square brackets after a string do **indexing** and **slicing**.

**One number, `s[i]`**, gets one character. Counting starts at 0, and negative
numbers count back from the end, so `s[-1]` is the last character.

**`s[a:b]`** is a slice. It runs from index `a` up to **but not including** `b`,
which is why `s[0:5]` gives `'hello'` (indexes 0 to 4).

- Leave out `a` and the slice starts at the beginning: `s[:5]` -> `'hello'`
- Leave out `b` and it runs to the end: `s[6:]` -> `'world'`
- Negative numbers work here too: `s[-5:]` -> `'world'`

**`s[a:b:step]`** adds a step size.

- `s[::2]` -> `'hlowrd'` takes every 2nd character
- `s[::-1]` -> `'dlrow olleh'` uses a step of -1, which walks backward and
  reverses the string

Slicing never raises an index error: `s[0:100]` simply returns the whole
string (but `s[100]` does raise `IndexError`). Lists use the same syntax, so
`nums[1:3]` and `nums[::-1]` work the same way.
