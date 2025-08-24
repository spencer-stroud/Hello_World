# Engineering Python Examples
# This file contains examples covering all your course modules

# ========================================
# Module 1: Programming Fundamentals
# ========================================
print("=== Module 1: Programming Fundamentals ===")
print("Engineering Problem: Calculate the area of a rectangular beam")

# Basic sequence - step by step instructions
length = 10.5  # meters
width = 0.3    # meters
area = length * width
print(f"Beam dimensions: {length}m x {width}m")
print(f"Cross-sectional area: {area} square meters")

# ========================================
# Module 2: Variables and Expressions
# ========================================
print("\n=== Module 2: Variables and Expressions ===")
print("Engineering Problem: Calculate stress in a steel beam")

# Variables to store material properties
steel_density = 7850  # kg/m³
gravity = 9.81       # m/s²
beam_length = 5.0    # meters
beam_mass = steel_density * 0.3 * 0.2 * beam_length  # mass = density * volume
force = beam_mass * gravity  # weight force
cross_section = 0.3 * 0.2   # m²
stress = force / cross_section  # Pa

print(f"Beam mass: {beam_mass:.2f} kg")
print(f"Force: {force:.2f} N")
print(f"Stress: {stress:.2f} Pa")

# ========================================
# Module 3: Data Types in Python
# ========================================
print("\n=== Module 3: Data Types in Python ===")
print("Engineering Problem: Material properties database")

# Different data types
material_name = "Aluminum 6061"  # string
tensile_strength = 310.0         # float (MPa)
melting_point = 650              # integer (°C)
is_heat_treatable = True         # boolean
properties = ["lightweight", "corrosion_resistant", "good_machinability"]  # list

print(f"Material: {material_name}")
print(f"Tensile Strength: {tensile_strength} MPa")
print(f"Melting Point: {melting_point}°C")
print(f"Heat Treatable: {is_heat_treatable}")
print(f"Properties: {properties}")

# ========================================
# Module 4: Branching (Decision Structures)
# ========================================
print("\n=== Module 4: Branching ===")
print("Engineering Problem: Material selection based on temperature")

def select_material(temperature):
    """Select appropriate material based on operating temperature"""
    if temperature < 100:
        return "Aluminum - Good for low temperature applications"
    elif temperature < 500:
        return "Steel - Suitable for moderate temperatures"
    elif temperature < 1000:
        return "Titanium - High temperature resistance"
    else:
        return "Ceramic - Extreme temperature applications"

# Test the function
test_temps = [50, 200, 600, 1200]
for temp in test_temps:
    material = select_material(temp)
    print(f"Temperature {temp}°C: {material}")

# ========================================
# Module 5: Loops
# ========================================
print("\n=== Module 5: Loops ===")
print("Engineering Problem: Calculate deflection along a beam")

import math

# Beam deflection calculation using a loop
beam_length = 10.0  # meters
load = 1000        # N
elastic_modulus = 200e9  # Pa (steel)
moment_of_inertia = 0.001  # m⁴

print("Position (m) | Deflection (mm)")
print("-" * 30)

# For loop to calculate deflection at different positions
for position in range(0, 11, 2):  # 0, 2, 4, 6, 8, 10 meters
    x = position
    # Simple beam deflection formula (simplified)
    deflection = (load * x * (beam_length - x)) / (2 * elastic_modulus * moment_of_inertia)
    deflection_mm = deflection * 1000  # convert to mm
    print(f"{x:10.1f} | {deflection_mm:12.3f}")

# While loop example - find when deflection exceeds limit
print("\nFinding when deflection exceeds 5mm:")
position = 0
max_deflection = 0.005  # 5mm in meters
while position <= beam_length:
    deflection = (load * position * (beam_length - position)) / (2 * elastic_modulus * moment_of_inertia)
    if deflection > max_deflection:
        print(f"Deflection exceeds 5mm at position {position}m")
        break
    position += 0.1

# ========================================
# Module 6: Functions
# ========================================
print("\n=== Module 6: Functions ===")
print("Engineering Problem: Structural analysis functions")

def calculate_moment_of_inertia(width, height):
    """Calculate moment of inertia for rectangular cross-section"""
    return (width * height**3) / 12

def calculate_bending_stress(moment, distance, moment_of_inertia):
    """Calculate bending stress using σ = My/I"""
    return (moment * distance) / moment_of_inertia

def calculate_safety_factor(yield_strength, actual_stress):
    """Calculate safety factor"""
    return yield_strength / actual_stress

# Test the functions
width = 0.2  # meters
height = 0.3  # meters
moment = 5000  # N⋅m
yield_strength = 250e6  # Pa

I = calculate_moment_of_inertia(width, height)
stress = calculate_bending_stress(moment, height/2, I)
safety_factor = calculate_safety_factor(yield_strength, stress)

print(f"Moment of Inertia: {I:.6f} m⁴")
print(f"Bending Stress: {stress:.2f} Pa")
print(f"Safety Factor: {safety_factor:.2f}")

# ========================================
# Module 7: Strings
# ========================================
print("\n=== Module 7: Strings ===")
print("Engineering Problem: Generate engineering reports")

def generate_material_report(material_name, properties_dict):
    """Generate a formatted material report"""
    report = f"""
MATERIAL ANALYSIS REPORT
=======================
Material: {material_name.upper()}
Properties:
"""
    
    for property_name, value in properties_dict.items():
        # Format property names nicely
        formatted_name = property_name.replace('_', ' ').title()
        report += f"  • {formatted_name}: {value}\n"
    
    return report

# Test string operations
material_data = {
    "tensile_strength": "310 MPa",
    "yield_strength": "276 MPa",
    "elastic_modulus": "68.9 GPa",
    "density": "2.70 g/cm³"
}

report = generate_material_report("Aluminum 6061", material_data)
print(report)

# String formatting examples
temperature = 25.5
pressure = 101.325
print(f"Operating Conditions: {temperature}°C, {pressure} kPa")
print("Operating Conditions: {}°C, {} kPa".format(temperature, pressure))

# ========================================
# Module 8: Lists and Dictionaries
# ========================================
print("\n=== Module 8: Lists and Dictionaries ===")
print("Engineering Problem: Material database and analysis")

# Lists for storing data
materials = ["Steel", "Aluminum", "Titanium", "Copper", "Brass"]
densities = [7850, 2700, 4500, 8960, 8470]  # kg/m³
strengths = [400, 310, 950, 220, 338]      # MPa

# Dictionary for material properties
material_properties = {
    "Steel": {
        "density": 7850,
        "tensile_strength": 400,
        "elastic_modulus": 200,
        "cost": 0.8
    },
    "Aluminum": {
        "density": 2700,
        "tensile_strength": 310,
        "elastic_modulus": 69,
        "cost": 2.5
    },
    "Titanium": {
        "density": 4500,
        "tensile_strength": 950,
        "elastic_modulus": 116,
        "cost": 15.0
    }
}

# List operations
print("Available materials:", materials)
print("Material with highest strength:", materials[strengths.index(max(strengths))])

# Dictionary operations
print("\nMaterial Analysis:")
for material, properties in material_properties.items():
    strength_to_weight = properties["tensile_strength"] / properties["density"]
    print(f"{material}: Strength-to-weight ratio = {strength_to_weight:.2f} MPa⋅m³/kg")

# ========================================
# Module 9: Modules
# ========================================
print("\n=== Module 9: Modules ===")
print("Engineering Problem: Using math module for calculations")

import math
import random

# Using math module for engineering calculations
def calculate_circular_area(radius):
    """Calculate area of a circle"""
    return math.pi * radius**2

def calculate_beam_deflection(load, length, elastic_modulus, moment_of_inertia):
    """Calculate maximum deflection of a simply supported beam"""
    return (5 * load * length**4) / (384 * elastic_modulus * moment_of_inertia)

# Test calculations
radius = 0.05  # 5cm radius
area = calculate_circular_area(radius)
print(f"Cross-sectional area of circular beam: {area:.6f} m²")

# Using random module for Monte Carlo simulation
print("\nMonte Carlo Simulation - Material Strength Variation:")
strength_mean = 400  # MPa
strength_std = 20    # MPa

simulated_strengths = []
for _ in range(10):
    # Generate random strength with normal distribution
    strength = random.gauss(strength_mean, strength_std)
    simulated_strengths.append(strength)

print(f"Simulated strengths: {[round(s, 1) for s in simulated_strengths]}")
print(f"Average strength: {sum(simulated_strengths)/len(simulated_strengths):.1f} MPa")

# ========================================
# Module 10: Files
# ========================================
print("\n=== Module 10: Files ===")
print("Engineering Problem: Reading and writing test data")

# Writing test data to a file
test_data = """Material,Test_Number,Load_N,Displacement_mm,Stress_MPa
Steel,1,1000,0.5,200
Steel,2,1500,0.8,300
Aluminum,1,800,1.2,160
Aluminum,2,1200,1.8,240
Titanium,1,2000,0.3,400
Titanium,2,2500,0.4,500"""

# Write data to file
with open("tensile_test_data.csv", "w") as file:
    file.write(test_data)

print("Test data written to tensile_test_data.csv")

# Reading and processing the data
def analyze_test_data(filename):
    """Read and analyze tensile test data"""
    materials_data = {}
    
    with open(filename, "r") as file:
        lines = file.readlines()
        
    # Skip header
    for line in lines[1:]:
        parts = line.strip().split(",")
        material = parts[0]
        stress = float(parts[4])
        
        if material not in materials_data:
            materials_data[material] = []
        materials_data[material].append(stress)
    
    # Calculate averages
    print("\nTest Results Analysis:")
    for material, stresses in materials_data.items():
        avg_stress = sum(stresses) / len(stresses)
        max_stress = max(stresses)
        print(f"{material}: Average = {avg_stress:.1f} MPa, Max = {max_stress:.1f} MPa")

# Analyze the data
analyze_test_data("tensile_test_data.csv")

# ========================================
# Module 11: Plotting
# ========================================
print("\n=== Module 11: Plotting ===")
print("Engineering Problem: Stress-strain curve visualization")

try:
    import matplotlib.pyplot as plt
    import numpy as np
    
    # Generate stress-strain data for different materials
    strain = np.linspace(0, 0.1, 100)  # 0 to 10% strain
    
    # Material properties (simplified linear elastic model)
    materials_plot = {
        "Steel": {"E": 200e9, "yield_strain": 0.002},
        "Aluminum": {"E": 69e9, "yield_strain": 0.003},
        "Titanium": {"E": 116e9, "yield_strain": 0.004}
    }
    
    plt.figure(figsize=(10, 6))
    
    for material, props in materials_plot.items():
        # Calculate stress (simplified)
        stress = props["E"] * strain
        # Apply yield limit
        yield_stress = props["E"] * props["yield_strain"]
        stress = np.where(strain > props["yield_strain"], yield_stress, stress)
        
        plt.plot(strain * 100, stress / 1e6, label=material, linewidth=2)
    
    plt.xlabel("Strain (%)")
    plt.ylabel("Stress (MPa)")
    plt.title("Stress-Strain Curves for Different Materials")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig("stress_strain_curves.png")
    print("Stress-strain plot saved as stress_strain_curves.png")
    
except ImportError:
    print("Matplotlib not available. Install with: pip install matplotlib")

print("\n=== All Engineering Examples Complete! ===")
print("These examples cover all 11 modules of your Python course.")
print("Each example demonstrates real engineering applications while teaching Python concepts.")
