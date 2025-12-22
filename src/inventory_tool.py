import csv
import matplotlib.pyplot as plt

def read_sales_data(file_path):
    sales = []
    with open(file_path, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            sales.append(row)
    return sales

def calculate_total_sales(data):
    total = 0
    for row in data:
        total += int(row["quantity"]) * int(row["price"])
    return total

def item_wise_summary(data):
    summary = {}
    for row in data:
        item = row["item"]
        quantity = int(row["quantity"])
        if item in summary:
            summary[item] += quantity
        else:
            summary[item] = quantity
    return summary

def low_stock_items(summary, threshold=3):
    low_stock = {}
    for item in summary:
        if summary[item] <= threshold:
            low_stock[item] = summary[item]
    return low_stock

def show_sales_chart(summary):
    items = list(summary.keys())
    quantities = list(summary.values())

    plt.bar(items, quantities)
    plt.xlabel("Items")
    plt.ylabel("Quantity Sold")
    plt.title("Top Selling Items")
    plt.show()

def main():
    data = read_sales_data("data/sales_data.csv")
    summary = item_wise_summary(data)

    while True:
        print("\nInventory & Sales Analysis Tool")
        print("1. View total sales")
        print("2. View item-wise sales summary")
        print("3. View top-selling items (chart)")
        print("4. View low-stock items")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            total_sales = calculate_total_sales(data)
            print(f"\nTotal Sales: ₹ {total_sales}")

        elif choice == "2":
            print("\nItem-wise Sales Summary:")
            for item in summary:
                print(f"{item} : {summary[item]} units")

        elif choice == "3":
            show_sales_chart(summary)

        elif choice == "4":
            low_stock = low_stock_items(summary)
            print("\nLow Stock Items:")
            if not low_stock:
                print("None")
            else:
                for item in low_stock:
                    print(f"{item} : {low_stock[item]} units")

        elif choice == "5":
            print("Exiting program.")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
