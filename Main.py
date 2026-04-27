print("--- Heart Rate Age Estimator ---")

try:
    fcm = int(input("Enter the Maximum Heart Rate measured (BPM): "))
    
    estimated_age = 220 - fcm
    
    if estimated_age < 0:
        print(f"Error: {fcm} BPM is biologically impossible for this calculation.")
    else:
        print(f"Estimated Age: {estimated_age} years old")
        
        if estimated_age >= 18:
            print("Status: Access Granted (Adult) ✅")
        else:
            print("Status: Access Denied (Minor) ❌")

except ValueError:
    print("Invalid input! Please enter a whole number.")
