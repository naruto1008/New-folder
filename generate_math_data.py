
import json
import random

def generate_math_data():
    data = []

    # 1. Derivatives (Power Rule)
    # d/dx (ax^n) = anx^(n-1)
    for _ in range(50):
        a = random.randint(1, 10)
        n = random.randint(2, 10)
        
        problem = f"Find the derivative of {a}x^{n} with respect to x."
        answer = f"The derivative is {a*n}x^{n-1}."
        
        data.append({
            "instruction": "Solve the following calculus problem.",
            "input": problem,
            "output": answer
        })

    # 2. Derivatives (Trig)
    trig_derivs = [
        ("sin(x)", "cos(x)"),
        ("cos(x)", "-sin(x)"),
        ("tan(x)", "sec^2(x)"),
        ("ln(x)", "1/x"),
        ("e^x", "e^x")
    ]
    for func, deriv in trig_derivs:
        data.append({
            "instruction": "Find the derivative.",
            "input": f"d/dx({func})",
            "output": deriv
        })
        data.append({
            "instruction": "What is the derivative of this function?",
            "input": func,
            "output": f"The derivative of {func} is {deriv}."
        })

    # 3. Integrals (Power Rule)
    # integral(ax^n) = (a/(n+1))x^(n+1) + C
    for _ in range(50):
        a = random.randint(2, 10)
        n = random.randint(1, 5)
        # Make sure a is divisible by n+1 for clean numbers
        n = random.choice([1, 3, 4, 9]) # n+1 = 2, 4, 5, 10
        if n == 1: a = random.choice([2, 4, 6, 8, 10])
        if n == 3: a = random.choice([4, 8, 12])
        
        coeff = int(a / (n + 1))
        if coeff == 1: coeff = ""
        
        problem = f"Find the indefinite integral of {a}x^{n} dx."
        answer = f"The integral is {coeff}x^{n+1} + C."
        
        data.append({
            "instruction": "Solve the integral.",
            "input": problem,
            "output": answer
        })

    # 4. Physics Formulas
    physics_formulas = [
        ("Newton's Second Law", "F = ma (Force = mass * acceleration)"),
        ("Kinetic Energy", "KE = 0.5 * m * v^2"),
        ("Potential Energy", "PE = mgh"),
        ("Ohm's Law", "V = IR"),
        ("Power (Electrical)", "P = IV"),
        ("Velocity", "v = d/t"),
        ("Acceleration", "a = (vf - vi) / t"),
        ("Momentum", "p = mv"),
        ("Work", "W = Fd cos(theta)"),
        ("Density", "rho = m/V")
    ]
    for name, formula in physics_formulas:
        data.append({
            "instruction": "Provide the formula for the following concept.",
            "input": name,
            "output": f"The formula for {name} is {formula}."
        })

    # 5. Algebra Formulas
    algebra_formulas = [
        ("Quadratic Formula", "x = (-b ± sqrt(b^2 - 4ac)) / 2a"),
        ("Pythagorean Theorem", "a^2 + b^2 = c^2"),
        ("Area of a Circle", "A = pi * r^2"),
        ("Circumference of a Circle", "C = 2 * pi * r"),
        ("Area of a Triangle", "A = 0.5 * base * height"),
        ("Volume of a Sphere", "V = (4/3) * pi * r^3"),
        ("Slope Formula", "m = (y2 - y1) / (x2 - x1)"),
        ("Distance Formula", "d = sqrt((x2 - x1)^2 + (y2 - y1)^2)")
    ]
    for name, formula in algebra_formulas:
        data.append({
            "instruction": "What is the formula for this?",
            "input": name,
            "output": formula
        })

    # Shuffle and Save
    random.shuffle(data)
    
    with open('data/math_train.jsonl', 'w', encoding='utf-8') as f:
        for entry in data:
            f.write(json.dumps(entry) + '\n')

    print(f"Generated {len(data)} math training examples.")

if __name__ == "__main__":
    generate_math_data()
