def read_csv_file(filepath):
    data = []
    with open(filepath, 'r', encoding='utf-8') as file:
        lines = file.readlines()
        headers = lines[0].strip().split(',')

        for line in lines[1:]:
            values = line.strip().split(',')
            record = dict(zip(headers, values))
            data.append(record)

    return data


''' TASK 1 '''


def task1_find_extreme_employees(data, country_name):
    filtered_orgs = []

    # Step 1: Filter organisations by country and foundation year
    for org in data:
        if org["Country"] == country_name:
            try:
                year = int(org["Founded"])
                emp = int(org["Number of employees"])
                if 1981 <= year <= 2000:
                    org["Employees"] = emp
                    filtered_orgs.append(org)
            except ValueError:
                continue  # skip rows with invalid numbers

    if not filtered_orgs:
        return []

    # Step 2: Find maximum and minimum employee counts
    max_emp = max(org["Employees"] for org in filtered_orgs)
    min_emp = min(org["Employees"] for org in filtered_orgs)

    # Step 3: Get first organisation name with max and min employees
    max_org = next(org["Name"] for org in filtered_orgs if org["Employees"] == max_emp)
    min_org = next(org["Name"] for org in filtered_orgs if org["Employees"] == min_emp)

    return [max_org, min_org]

'''TASK 2'''

def task2_std_median_salary(data, country_name):
    def compute_std(values):
        if len(values) == 0:
            return None
        mean = sum(values) / len(values)
        variance = sum((x - mean) ** 2 for x in values) / len(values)
        return variance ** 0.5

    # Lists to collect salaries
    all_salaries = []
    country_salaries = []

    for org in data:
        try:
            salary = float(org["Median Salary"])
            all_salaries.append(salary)
            if org["Country"] == country_name:
                country_salaries.append(salary)
        except ValueError:
            continue

    std_country = compute_std(country_salaries)
    std_all = compute_std(all_salaries)

    return [std_country, std_all]

'''TASK 3'''

def task3_correlation_salary_profit(data, country_name):
    salaries = []
    profits = []

    for org in data:
        if org["Country"] == country_name:
            try:
                salary = float(org["Median Salary"])
                profit_2020 = float(org["Profits in 2020(Million)"])
                profit_2021 = float(org["Profits in 2021(Million)"])

                if profit_2021 > profit_2020:
                    salaries.append(salary)
                    profits.append(profit_2021)
            except ValueError:
                continue

    if len(salaries) == 0 or len(salaries) != len(profits):
        return None  # no valid data to compute correlation

    # Calculate means
    mean_salary = sum(salaries) / len(salaries)
    mean_profit = sum(profits) / len(profits)

    # Compute numerator and denominators
    numerator = sum((s - mean_salary) * (p - mean_profit) for s, p in zip(salaries, profits))
    denominator_salary = sum((s - mean_salary) ** 2 for s in salaries) ** 0.5
    denominator_profit = sum((p - mean_profit) ** 2 for p in profits) ** 0.5

    if denominator_salary == 0 or denominator_profit == 0:
        return None  # avoid division by zero

    correlation = numerator / (denominator_salary * denominator_profit)
    return correlation


data = read_csv_file("Organisations.csv")


