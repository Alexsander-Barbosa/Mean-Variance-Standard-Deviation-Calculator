import mean_var_std
from unittest import main

results, matrix = mean_var_std.calculate([0, 1, 2, 3, 4, 5, 6, 7, 8])
print("Resultados:")
for key, value in results.items():
    print(f"  {key}: {value}")
print("\nMatriz:")
print(matrix)

main(module='test_module', exit=False)