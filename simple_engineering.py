# Simple Engineering Python Examples
# Perfect for your first Python class!

print("=== Simple Engineering Examples ===")
print("These examples will help you learn Python with real engineering problems!")

# ========================================
# Example 1: Basic Calculations (Module 1-2)
# ========================================
print("\n--- Example 1: Basic Beam Calculations ---")

# Variables for a simple beam
length = 5.0      # meters
width = 0.2       # meters  
height = 0.3      # meters

# Calculate area and volume
area = width * height
volume = area * length

print(f"Beam dimensions: {length}m long, {width}m wide, {height}m tall")
print(f"Cross-sectional area: {area} square meters")
print(f"Total volume: {volume} cubic meters")

# ========================================
# Example 2: Material Selection (Module 4)
# ========================================
print("\n--- Example 2: Material Selection ---")

def choose_material(weight_limit):
    """Choose material based on weight limit"""
    if weight_limit < 100:
        return "Use Aluminum - it's lightweight!"
    elif weight_limit < 500:
        return "Use Steel - good strength and reasonable weight"
    else:
        return "Use Titanium - very strong but expensive"

# Test the function
test_weights = [50, 200, 1000]
for weight in test_weights:
    recommendation = choose_material(weight)
    print(f"For {weight}kg load: {recommendation}")

# ========================================
# Example 3: Simple Loop (Module 5)
# ========================================
print("\n--- Example 3: Calculate Deflection at Different Points ---")

# Simple beam deflection calculation
load = 1000  # Newtons
beam_length = 10  # meters

print("Position | Deflection")
print("---------|-----------")

# Loop through different positions along the beam
for position in [0, 2, 4, 6, 8, 10]:
    # Simple deflection formula (simplified)
    deflection = (load * position * (beam_length - position)) / 10000
    print(f"{position:7.0f} | {deflection:9.2f} mm")

# ========================================
# Example 4: Lists and Data (Module 8)
# ========================================
print("\n--- Example 4: Material Properties Database ---")

# Create lists of material data
materials = ["Steel", "Aluminum", "Copper"]
strengths = [400, 310, 220]  # MPa
densities = [7850, 2700, 8960]  # kg/m³

print("Material Properties:")
for i in range(len(materials)):
    material = materials[i]
    strength = strengths[i]
    density = densities[i]
    print(f"{material}: Strength = {strength} MPa, Density = {density} kg/m³")

# Find the strongest material
max_strength = max(strengths)
strongest_index = strengths.index(max_strength)
print(f"\nStrongest material: {materials[strongest_index]} ({max_strength} MPa)")

# ========================================
# Example 5: Simple Function (Module 6)
# ========================================
print("\n--- Example 5: Safety Factor Calculator ---")

def calculate_safety_factor(yield_strength, working_stress):
    """Calculate how safe a design is"""
    safety_factor = yield_strength / working_stress
    return safety_factor

# Test the function
yield_strength = 400  # MPa
working_stress = 200  # MPa

safety = calculate_safety_factor(yield_strength, working_stress)
print(f"Yield strength: {yield_strength} MPa")
print(f"Working stress: {working_stress} MPa")
print(f"Safety factor: {safety}")

if safety > 2:
    print("Design is very safe!")
elif safety > 1.5:
    print("Design is safe.")
else:
    print("Design needs improvement!")

# ========================================
# Example 6: String Formatting (Module 7)
# ========================================
print("\n--- Example 6: Engineering Report Generator ---")

def create_report(material, strength, cost):
    """Create a simple material report"""
    report = f"""
MATERIAL REPORT
==============
Material: {material}
Strength: {strength} MPa
Cost: ${cost} per kg
"""
    return report

# Generate a report
steel_report = create_report("Steel", 400, 0.8)
print(steel_report)

# ========================================
# Example 7: File Operations (Module 10)
# ========================================
print("--- Example 7: Saving Test Results ---")

# Create some test data
test_results = """Material,Test_Number,Strength_MPa
Steel,1,395
Steel,2,405
Aluminum,1,305
Aluminum,2,315"""

# Save to file
with open("test_results.csv", "w") as file:
    file.write(test_results)

print("Test results saved to test_results.csv")

# Read and display the data
print("\nReading test results:")
with open("test_results.csv", "r") as file:
    for line in file:
        print(line.strip())

print("\n=== All Examples Complete! ===")
print("Try running this file to see the output!")
print("Then experiment by changing the values and see what happens!")
