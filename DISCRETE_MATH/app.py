from flask import Flask, render_template, request
import itertools
import re

app = Flask(__name__)

def generate_truth_table(expression):
    # 1. ignoring uppercase/lowercase
    clean_expr = re.sub(r'\b(AND|OR|NOT)\b', '', expression, flags=re.IGNORECASE)
    
    # 2. Extract the unique variables from whatever letters are left
    vars_in_expr = sorted(list(set(re.findall(r'[A-Za-z]', clean_expr))))
    
    # ... (the rest of the code stays exactly the same)
    
    if not vars_in_expr:
        return None, "No variables found in expression."

    # Map standard logic keywords to Python's internal logic operators
    python_expr = expression.replace('AND', 'and').replace('OR', 'or').replace('NOT', 'not')
    
    # Generate all possible True/False combinations for the number of variables
    combinations = list(itertools.product([False, True], repeat=len(vars_in_expr)))
    
    table_data = []
    for combo in combinations:
        # Create a dictionary mapping the variable names to the current True/False combo
        env = dict(zip(vars_in_expr, combo))
        try:
            # evaluate the boolean expression
            result = eval(python_expr, {}, env)
            
            # (Converting True/False to 1/0)
            row = {var: 1 if val else 0 for var, val in env.items()}
            row['Result'] = 1 if result else 0
            table_data.append(row)
        except Exception as e:
            return None, f"Invalid syntax. Please use AND, OR, NOT. Error: {e}"
            
    return vars_in_expr, table_data

@app.route('/', methods=['GET', 'POST'])
def index():
    table_data = None
    variables = None
    error = None
    expression = ""

    if request.method == 'POST':
        # standardize it to uppercase
        expression = request.form.get('expression').upper()
        variables, result = generate_truth_table(expression)
        
        if variables is None:
            error = result # error message
        else:
            table_data = result

    return render_template('index.html', table_data=table_data, variables=variables, error=error, expression=expression)

if __name__ == '__main__':
    app.run(debug=True)