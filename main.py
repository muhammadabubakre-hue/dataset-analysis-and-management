def read_numerical_file(file_path):
    data = [] 
    try:
        with open(file_path, 'r') as file:
            lines = file.readlines()
            head = []
            for index, line in enumerate(lines):
                if index == 0: 
                    head.extend(line.rstrip('\n').split(','))
                    continue

                student_dict = dict()
                for i in range(len(head)):
                    student_data = line.rstrip('\n').split(',')
                    headcol = head[i]
                    student_dict[headcol] = student_data[i]
                data.append(student_dict)
        if not data:
            raise ValueError("This file does not contain a valid numeric data.")
        return data
    except FileNotFoundError:
        print("Error: This File does not exist.")
        return None
    except ValueError as ve:
        print(f"Error: {ve}")
        return None

def calculate_total(dataset):
    total = 0
    for num in dataset:
        total += num
    return total

def calculate_average(dataset):
    if len(dataset) == 0:
        return 0
    return calculate_total(dataset) / len(dataset)

def calculate_minimum(dataset):
    if not dataset:
        return None
    min_val = dataset[0]
    for num in dataset:
        if num < min_val:
            min_val = num
    return min_val

def calculate_maximum(dataset):
    if not dataset:
        return None
    max_val = dataset[0]
    for num in dataset:
        if num > max_val:
            max_val = num
    return max_val

def get_unique_categories(file_path):
    """Read categorical data and return unique values as a set."""
    categories = set()
    try:
        with open(file_path, 'r') as file:
            for line in file:
                for item in line.strip().split(','):
                    categories.add(item.strip())
        return categories
    except FileNotFoundError:
        print("Error: File does not exist.")
        return None

class DataSet:
    def __init__(self, numeric_file, threshold=50):
        self.numeric_file = numeric_file
        self.threshold = threshold
        self.name = self.numeric_file["Name"]
        self.data = []
        self.total = 0
        self.average = 0
        self.minimum = 0
        self.maximum = 0

    def load_data(self):
        self.data = [int(v) for k, v in self.numeric_file.items() if k != "Name"]
        if self.data is None:
            self.data = []

    def calculate_statistics(self):
        if self.data:
            self.total = calculate_total(self.data)
            self.average = calculate_average(self.data)
            self.minimum = calculate_minimum(self.data)
            self.maximum = calculate_maximum(self.data)

    def display_results(self):
        # print("\n----- Data Analysis Results -----")
        # print(f"Total: {self.total}")
        # print(f"Name: {self.name}")
        # print(f"Average: {self.average}")
        # print(f"Minimum: {self.minimum}")
        # print(f"Maximum: {self.maximum}")
        # if self.average > self.threshold:
        #     print("Performance: High Performance")
        # else:
        #     print("Performance: Needs Improvement")

        print(f"{self.name:<20} {self.total:^10} {self.average:^10} {self.minimum:^10} {self.maximum:^10} {'High Performance' if self.average > self.threshold else 'Needs Imporvemnt'}")

if __name__ == "__main__":
    numeric_file = "courses.csv"       
    threshold = 50

    numeric_file_data = read_numerical_file(numeric_file)
    print(f"{'Name':<20} {'Total':^10} {'Average':^10} {'Minimum':^10} {'Maximum':^10} {'Comment':<30}")
    for data in numeric_file_data:
        dataset = DataSet(data, threshold)
        dataset.load_data()
        dataset.calculate_statistics()
        dataset.display_results()
