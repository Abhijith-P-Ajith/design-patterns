# Without Strategy — one class doing too much

class Sorter:
    def sort(self, data, method):
        # Every new algorithm = edit this class
        if method == "bubble":
            # bubble sort logic
            n = len(data)
            for i in range(n):
                for j in range(n - i - 1):
                    if data[j] > data[j+1]:
                        data[j], data[j+1] = data[j+1], data[j]
        elif method == "quick":
            data.sort()  # simplified
        elif method == "merge":
            data.sort()  # simplified
        # Adding "radix" sort = open this file and add another elif
        return data

s = Sorter()
print(s.sort([3,1,2], "bubble"))