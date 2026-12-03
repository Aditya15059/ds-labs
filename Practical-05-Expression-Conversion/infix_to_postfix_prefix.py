"""INFIX TO POSTFIX/PREFIX CONVERSION AND EXPRESSION EVALUATION
Theory: Infix places operators between operands; postfix places them after
operands; prefix places them before. Stack conversion manages precedence and
parentheses. Prefix conversion uses an expression tree and preorder traversal.
Algorithm: postfix scans left-to-right, appending operands and using a stack
for operators; prefix parses by precedence into (operator,left,right) nodes
and emits preorder. Evaluation scans postfix left-to-right and prefix
right-to-left, using a value stack.
Complexity: O(n) time for tokenization, conversion, traversal and evaluation;
O(n) auxiliary space for tokens, stacks or expression tree.
Manual note: its algorithms describe evaluation but its supplied menu code
only converts; evaluation options below implement the described algorithms.
"""
import re
OPS={"+","-","*","/","%","^"}
PREC={"+":1,"-":1,"*":2,"/":2,"%":2,"^":3}

def tokenize(expression):
    tokens=re.findall(r"\d+(?:\.\d+)?|[A-Za-z_]\w*|[()+\-*/%^]",expression.replace(" ",""))
    if "".join(tokens)!=expression.replace(" ",""): raise ValueError("Invalid character")
    return tokens

def infix_to_postfix(expression):
    stack=[]; out=[]
    for t in tokenize(expression):
        if t not in OPS and t not in ("(",")"): out.append(t)
        elif t=="(": stack.append(t)
        elif t==")":
            while stack and stack[-1]!="(": out.append(stack.pop())
            if not stack: raise ValueError("Mismatched parentheses")
            stack.pop()
        else:
            while stack and stack[-1]!="(" and (PREC[stack[-1]]>PREC[t] or (PREC[stack[-1]]==PREC[t] and t!="^")):
                out.append(stack.pop())
            stack.append(t)
    while stack:
        if stack[-1]=="(": raise ValueError("Mismatched parentheses")
        out.append(stack.pop())
    return out

def infix_to_prefix(expression):
    tokens=tokenize(expression); pos=0
    def primary():
        nonlocal pos
        if pos>=len(tokens): raise ValueError("Incomplete expression")
        t=tokens[pos]
        if t=="(":
            pos+=1; node=parse(0)
            if pos>=len(tokens) or tokens[pos]!=")": raise ValueError("Mismatched parentheses")
            pos+=1; return node
        if t in OPS or t==")": raise ValueError("Expected operand")
        pos+=1; return t
    def parse(minp):
        nonlocal pos
        left=primary()
        while pos<len(tokens) and tokens[pos] in OPS and PREC[tokens[pos]]>=minp:
            op=tokens[pos]; p=PREC[op]; pos+=1
            right=parse(p if op=="^" else p+1)
            left=(op,left,right)
        return left
    if not tokens: raise ValueError("Expression cannot be empty")
    tree=parse(0)
    if pos!=len(tokens): raise ValueError("Unexpected token: "+tokens[pos])
    def pre(node):
        return [node[0]]+pre(node[1])+pre(node[2]) if isinstance(node,tuple) else [node]
    return pre(tree)

def val(t):
    try: return float(t) if "." in t else int(t)
    except ValueError: raise ValueError("Evaluation requires numeric operands: "+t)

def apply(op,a,b):
    return {"+":lambda:a+b,"-":lambda:a-b,"*":lambda:a*b,"/":lambda:a/b,"%":lambda:a%b,"^":lambda:a**b}[op]()

def evaluate_postfix(tokens):
    s=[]
    for t in tokens:
        if t not in OPS: s.append(val(t))
        else:
            if len(s)<2: raise ValueError("Invalid postfix expression")
            b=s.pop(); a=s.pop(); s.append(apply(t,a,b))
    if len(s)!=1: raise ValueError("Invalid postfix expression")
    return s[0]

def evaluate_prefix(tokens):
    s=[]
    for t in reversed(tokens):
        if t not in OPS: s.append(val(t))
        else:
            if len(s)<2: raise ValueError("Invalid prefix expression")
            a=s.pop(); b=s.pop(); s.append(apply(t,a,b))
    if len(s)!=1: raise ValueError("Invalid prefix expression")
    return s[0]

if __name__=="__main__":
    while True:
        print("\n--- INFIX EXPRESSION CONVERSION ---\n1. Infix to Postfix\n2. Infix to Prefix\n3. Evaluate Postfix\n4. Evaluate Prefix\n5. Exit")
        choice=input("Enter your choice: ")
        try:
            if choice=="1": print("Postfix:"," ".join(infix_to_postfix(input("Enter infix expression: "))))
            elif choice=="2": print("Prefix:"," ".join(infix_to_prefix(input("Enter infix expression: "))))
            elif choice=="3": print("Result:",evaluate_postfix(tokenize(input("Enter postfix expression: "))))
            elif choice=="4": print("Result:",evaluate_prefix(tokenize(input("Enter prefix expression: "))))
            elif choice=="5": print("Program terminated."); break
            else: print("Invalid choice. Please try again.")
        except (ValueError,ZeroDivisionError) as e: print("Error:",e)
