import numpy as np

arr = np.arange(1, 21)
print(arr)

odd_numbers = np.arange(1, 40, 2)
print(odd_numbers)

zeros_array = np.zeros(10)
print(zeros_array)

filled_matrix = np.full((5, 5), 7)
print(filled_matrix)

arr = np.array([5, 10, 15, 20, 25, 30, 35, 40])
print(arr)

first_three = arr[:3]
print(first_three)

last_two = arr[-2:]
print(last_two)

slice_2_to_5 = arr[2:5]
print(slice_2_to_5)

arr[arr > 25] = -1
print(arr)

numbers = np.arange(1, 31)
print(numbers)

greater_than_15 = numbers[numbers > 15]
print(greater_than_15)

divisible_by_4 = numbers[numbers % 4 == 0]
print(divisible_by_4)

even_count = (numbers % 2 == 0).sum()
print(even_count)

numbers[numbers % 2 != 0] = 0
print(numbers)

matrix_3x3 = np.arange(1, 10).reshape(3, 3)
print(matrix_3x3)

matrix_plus_10 = matrix_3x3 + 10
print(matrix_plus_10)

matrix_times_2 = matrix_3x3 * 2
print(matrix_times_2)

row = np.array([1, 2, 3])
result = matrix_3x3 - row
print(result)

data = np.array([3, 7, 10, 15, 20, 25, 30])
print(data)

replaced = np.where(data > 15, 100, data)
print(replaced)

clipped = np.clip(data, 5, 20)
print(clipped)

minimum = np.min(data)
maximum = np.max(data)
mean_value = np.mean(data)

print(minimum)
print(maximum)
print(mean_value)

above_mean_count = (data > mean_value).sum()
print(above_mean_count)


matrix = np.arange(1, 17).reshape(4, 4)
print(matrix)

row_sums = matrix.sum(axis=1)
print(row_sums)

column_sums = matrix.sum(axis=0)
print(column_sums)

row_means = matrix.mean(axis=1)
print(row_means)

max_value = matrix.max()
print(max_value)


temps = np.array([18, 20, 22, 19, 24, 26, 21])
print(temps)

avg_temp = temps.mean()
print(avg_temp)

above_avg_days = (temps > avg_temp).sum()
print(above_avg_days)

temps_adjusted = np.where(temps < avg_temp, avg_temp, temps)
print(temps_adjusted)

highest_temp = temps.max()
lowest_temp = temps.min()
print(highest_temp)
print(lowest_temp)

labels = np.where(temps >= 23, "Hot", "Normal")
print(labels)


random_matrix = np.random.randint(1, 51, size=(5, 5))
print(random_matrix)

random_matrix[random_matrix < 25] = 0
print(random_matrix)

count_gt_40 = (random_matrix > 40).sum()
print(count_gt_40)
