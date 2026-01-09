import numpy as np

arr = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])

print(f"1. Element at (3,1): {arr[2, 0]}")
print(f"2. Second column: {arr[:, 1]}")
print(f"3. Data type: {arr.dtype}")

arr_copy = arr.copy()
arr_copy[0, 0] = 999
print(f"4. Original affected by copy change? {arr[0, 0] == arr_copy[0, 0]}")

arr_view = arr.view()
arr_view[0, 0] = 100
print(f"5. Original affected by view change? {arr[0, 0] == 100} (Value: {arr[0, 0]})")

print(f"6. Shape: {arr.shape}")

print("7. Elements and positions:")
for row_idx, row in enumerate(arr):
    for col_idx, value in enumerate(row):
        print(f"   Value {value} is at Row {row_idx}, Col {col_idx}")

arr2 = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
v_stack = np.vstack((arr, arr2))
h_stack = np.hstack((arr, arr2))
print("8. Joined Vertically:\n", v_stack)
print("8. Joined Horizontally:\n", h_stack)

split_arr = np.hsplit(arr, 3)
print("9. Split arrays (columns):", split_arr)

pos = np.where(arr == 60)
print(f"10. Position of 60: Row {pos[0][0]}, Col {pos[1][0]}")

sorted_arr = np.sort(arr, axis=1)
print("11. Sorted rows:\n", sorted_arr)

filtered = arr[arr > 50]
print(f"12. Elements > 50: {filtered}")

rand_arr = np.random.randint(1, 101, size=(2, 3))
print("13. Random 2x3 array:\n", rand_arr)

sqrt_arr = np.sqrt(arr)
print("14. Square root of array:\n", sqrt_arr)