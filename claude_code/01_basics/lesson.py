"""Lesson 1: variables and strings.

Run this file with:  python 01_basics/lesson.py
Read the code and the output side by side. Then change things and run it again.
"""

# --- 1. Variables -----------------------------------------------------------
# A variable is a name that points to a value. Use lowercase_with_underscores.
server_name = "web-01"
port = 8080
is_running = True

print("1. Variables")
print(server_name, port, is_running)
print(type(server_name), type(port), type(is_running))
print()

# --- 2. f-strings -----------------------------------------------------------
# Put an f before the quotes and you can drop variables into {}.
print("2. f-strings")
print(f"{server_name} is listening on port {port}")
print()

# --- 3. Changing case and trimming whitespace ------------------------------
# String methods return a NEW string. The original is not changed.
raw = "   Web-01  \n"
print("3. String methods")
print(repr(raw))  # repr() shows hidden characters like spaces and \n
print(repr(raw.strip()))  # removes spaces and newlines at both ends
print(raw.strip().lower())  # methods can be chained
print(raw.strip().upper())
print()

# --- 4. Splitting and joining ----------------------------------------------
# Very common in DevOps: breaking a line of text into parts.
log_line = "2026-12-02 19:45:01 ERROR disk almost full"
parts = log_line.split()  # split on whitespace -> a list of strings
print("4. split and join")
print(parts)
print("level:", parts[2])  # lists start counting at 0
print("-".join(["backup", "2026", "12", "02"]))  # the opposite of split
print()

# --- 5. Checking what a string contains ------------------------------------
filename = "report.csv"
print("5. Checking strings")
print(filename.endswith(".csv"))  # True
print(filename.startswith("rep"))  # True
print("ERROR" in log_line)  # True: the `in` keyword searches inside a string
print()

# --- 6. Replacing text ------------------------------------------------------
path = "/home/john/old_project/notes.txt"
print("6. replace")
print(path.replace("old_project", "new_project"))
print()

# --- Try it yourself --------------------------------------------------------
# 1. Change server_name to your own machine's name and rerun.
# 2. Print only the message part of log_line ("disk almost full").
#    Hint: parts[3:] gives everything from index 3 onward, then join it.
# 3. When you're ready, open exercises.py.
