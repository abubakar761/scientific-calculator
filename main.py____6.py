import streamlit as st
import math
import ast
import operator

st.set_page_config(
    page_title="Abubakar Scientific Calculator",
    page_icon="🧮",
    layout="centered"
)

st.title("🧮 Abubakar's Calculator")
st.subheader("Scientific Calculator")
st.caption("Windows Style Advanced Calculator")

if "expression" not in st.session_state:
    st.session_state.expression = ""

if "result" not in st.session_state:
    st.session_state.result = ""

if "history" not in st.session_state:
    st.session_state.history = []

if "mode" not in st.session_state:
    st.session_state.mode = "DEG"

st.divider()

st.subheader("Calculator Mode")

mode = st.radio(
    "Select Mode",
    ["Standard", "Scientific"],
    horizontal=True
)

angle_mode = st.radio(
    "Angle",
    ["DEG", "RAD"],
    horizontal=True
)

st.session_state.mode = angle_mode

def add_value(value):
    st.session_state.expression += value

def clear():
    st.session_state.expression = ""
    st.session_state.result = ""

def clear_entry():
    st.session_state.expression = ""
    
def delete():
    st.session_state.expression = st.session_state.expression[:-1]

def calculate_expression(expression):
    try:
        functions = {
            "sqrt": math.sqrt,
            "sin": lambda x: math.sin(math.radians(x)) if st.session_state.mode == "DEG" else math.sin(x),
            "cos": lambda x: math.cos(math.radians(x)) if st.session_state.mode == "DEG" else math.cos(x),
            "tan": lambda x: math.tan(math.radians(x)) if st.session_state.mode == "DEG" else math.tan(x),
            "sinh": math.sinh,
            "cosh": math.cosh,
            "tanh": math.tanh,
            "log": math.log10,
            "ln": math.log,
            "factorial": math.factorial,
            "abs": abs,
            "exp": math.exp
        }

        operators = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.Pow: operator.pow,
            ast.Mod: operator.mod,
            ast.USub: operator.neg,
            ast.UAdd: operator.pos
        }

        def evaluate(node):
            if isinstance(node, ast.Constant):
                if isinstance(node.value, (int, float)):
                    return node.value
                raise ValueError("Invalid value")

            if isinstance(node, ast.Name):
                values = {
                    "pi": math.pi,
                    "e": math.e
                }
                if node.id in values:
                    return values[node.id]
                raise ValueError("Invalid function")

            if isinstance(node, ast.BinOp):
                op = type(node.op)

                if op not in operators:
                    raise ValueError("Invalid operator")

                left = evaluate(node.left)
                right = evaluate(node.right)

                if isinstance(node.op, ast.Pow) and abs(right) > 100:
                    raise ValueError("Power too large")

                return operators[op](left, right)

            if isinstance(node, ast.UnaryOp):
                op = type(node.op)

                if op not in operators:
                    raise ValueError("Invalid operator")

                return operators[op](evaluate(node.operand))

            if isinstance(node, ast.Call):
                if not isinstance(node.func, ast.Name):
                    raise ValueError("Invalid function")

                name = node.func.id

                if name not in functions:
                    raise ValueError("Invalid function")

                if node.keywords or len(node.args) != 1:
                    raise ValueError("Invalid arguments")

                return functions[name](evaluate(node.args[0]))

            raise ValueError("Invalid expression")

        tree = ast.parse(expression, mode="eval")
        answer = evaluate(tree.body)

        if isinstance(answer, complex) or not math.isfinite(answer):
            raise ValueError("Invalid result")

        st.session_state.result = str(answer)
        st.session_state.history.insert(
            0, expression + " = " + str(answer)
        )

    except ZeroDivisionError:
        st.session_state.result = "Cannot divide by zero"

    except:
        st.session_state.result = "Invalid Calculation"

def calculate():
    calculate_expression(st.session_state.expression)

st.subheader("Display")

with st.form("calculator_input"):
    st.text_input(
        "Enter Expression",
        key="expression",
        placeholder="Example: 25+15*2"
    )

    enter = st.form_submit_button(
        "Calculate  =",
        use_container_width=True
    )

if enter:
    calculate()

if st.session_state.result:
    st.success("Result: " + st.session_state.result)

st.divider()

st.subheader("Standard Keypad")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.button("C", on_click=clear, use_container_width=True)

with col2:
    st.button("CE", on_click=clear_entry, use_container_width=True)

with col3:
    st.button("⌫", on_click=delete, use_container_width=True)

with col4:
    st.button("÷", on_click=add_value, args=("/",), use_container_width=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.button("7", on_click=add_value, args=("7",), use_container_width=True)

with col2:
    st.button("8", on_click=add_value, args=("8",), use_container_width=True)

with col3:
    st.button("9", on_click=add_value, args=("9",), use_container_width=True)

with col4:
    st.button("×", on_click=add_value, args=("*",), use_container_width=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.button("4", on_click=add_value, args=("4",), use_container_width=True)

with col2:
    st.button("5", on_click=add_value, args=("5",), use_container_width=True)

with col3:
    st.button("6", on_click=add_value, args=("6",), use_container_width=True)

with col4:
    st.button("-", on_click=add_value, args=("-",), use_container_width=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.button("1", on_click=add_value, args=("1",), use_container_width=True)

with col2:
    st.button("2", on_click=add_value, args=("2",), use_container_width=True)

with col3:
    st.button("3", on_click=add_value, args=("3",), use_container_width=True)

with col4:
    st.button("+", on_click=add_value, args=("+",), use_container_width=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.button("±", on_click=add_value, args=("-",), use_container_width=True)

with col2:
    st.button("0", on_click=add_value, args=("0",), use_container_width=True)

with col3:
    st.button(".", on_click=add_value, args=(".",), use_container_width=True)

with col4:
    st.button("=", on_click=calculate, use_container_width=True)

st.divider()

if mode == "Scientific":

    st.subheader("Scientific Functions")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.button("sin", on_click=add_value, args=("sin(",), use_container_width=True)

    with col2:
        st.button("cos", on_click=add_value, args=("cos(",), use_container_width=True)

    with col3:
        st.button("tan", on_click=add_value, args=("tan(",), use_container_width=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.button("sinh", on_click=add_value, args=("sinh(",), use_container_width=True)

    with col2:
        st.button("cosh", on_click=add_value, args=("cosh(",), use_container_width=True)

    with col3:
        st.button("tanh", on_click=add_value, args=("tanh(",), use_container_width=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.button("√", on_click=add_value, args=("sqrt(",), use_container_width=True)

    with col2:
        st.button("x²", on_click=add_value, args=("**2",), use_container_width=True)

    with col3:
        st.button("x³", on_click=add_value, args=("**3",), use_container_width=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.button("log", on_click=add_value, args=("log(",), use_container_width=True)

    with col2:
        st.button("ln", on_click=add_value, args=("ln(",), use_container_width=True)

    with col3:
        st.button("1/x", on_click=add_value, args=("1/(",), use_container_width=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.button("π", on_click=add_value, args=("pi",), use_container_width=True)

    with col2:
        st.button("e", on_click=add_value, args=("e",), use_container_width=True)

    with col3:
        st.button("n!", on_click=add_value, args=("factorial(",), use_container_width=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.button("(", on_click=add_value, args=("(",), use_container_width=True)

    with col2:
        st.button(")", on_click=add_value, args=(")",), use_container_width=True)

    with col3:
        st.button("%", on_click=add_value, args=("/100",), use_container_width=True)

st.divider()

st.subheader("Calculation History")

if st.session_state.history:
    for item in st.session_state.history[:10]:
        st.write(item)
else:
    st.write("No calculations yet.")

if st.button("Clear History"):
    st.session_state.history = []

st.divider()

st.info("Type your calculation in the input box and press Enter, or use the on-screen buttons.")

st.caption("Developed by Abubakar | Python + Streamlit")