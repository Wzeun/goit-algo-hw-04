def total_salary(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            total = 0
            count = 0
            for line in file:
                count += 1
                line = line.strip()
                name, salary = line.split(",")
                salary = int(salary)
                total += salary
            average = int(total / count)
        return total, average
    except FileNotFoundError:
        return 0, 0
total, average = total_salary("salary_file.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")