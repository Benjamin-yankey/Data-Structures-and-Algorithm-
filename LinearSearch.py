def find_item(receipt, target):
    comparisons = 0
    
    for i in range(len(receipt)):
        comparisons += 1
        print(f"  Checking position {i}: '{receipt[i]}'")
        
        if receipt[i] == target:
            print(f"\n  Found '{target}' at position {i}")
            print(f"  Total items checked: {comparisons}")
            return i
    
    print(f"\n  '{target}' not found in receipt")
    print(f"  Total items checked: {comparisons}")
    return -1


# Grocery Receipt - 50 random items
grocery_receipt = [
    "Milk", "Bread", "Eggs", "Butter", "Cheese",
    "Yogurt", "Apples", "Bananas", "Oranges", "Grapes",
    "Carrots", "Tomatoes", "Lettuce", "Cucumber", "Broccoli",
    "Chicken", "Beef", "Pork", "Fish", "Shrimp",
    "Rice", "Pasta", "Cereal", "Oatmeal", "Flour",
    "Sugar", "Salt", "Pepper", "Oil", "Vinegar",
    "Ketchup", "Mustard", "Mayo", "Soap", "Shampoo",
    "Toothpaste", "Paper Towels", "Tissues", "Detergent", "Bleach",
    "Coffee", "Tea", "Juice", "Soda", "Water",
    "Chips", "Cookies", "Candy", "Ice Cream", "Avocados"
]

print("=" * 60)
print("GROCERY RECEIPT SEARCH - Linear Search Demo")
print("=" * 60)
print(f"\nTotal items on receipt: {len(grocery_receipt)}\n")


# TEST 1: Best Case - Item is FIRST
print("=" * 60)
print("TEST 1: BEST CASE - Looking for 'Milk' (first item)")
print("=" * 60)
find_item(grocery_receipt, "Milk")


# TEST 2: Worst Case - Item is LAST
print("\n" + "=" * 60)
print("TEST 2: WORST CASE - Looking for 'Avocados' (last item)")
print("=" * 60)
find_item(grocery_receipt, "Avocados")


# TEST 3: Item Not Found
print("\n" + "=" * 60)
print("TEST 3: ITEM NOT FOUND - Looking for 'Lobster'")
print("=" * 60)
find_item(grocery_receipt, "Lobster")


# TEST 4: Average Case - Item in Middle
print("\n" + "=" * 60)
print("TEST 4: AVERAGE CASE - Looking for 'Chicken' (middle)")
print("=" * 60)
find_item(grocery_receipt, "Chicken")


# Analysis
print("\n\n" + "=" * 60)
print("LINEAR SEARCH ANALYSIS")
print("=" * 60)

print("""
Q1: If "Avocados" is the very last item, how many items did you touch?
A1: N items (all 50 items)
    You had to check every single item before finding it at the end.

Q2: If the receipt is not in alphabetical order, is there any way 
    to skip items?
A2: No
    Because the receipt is unorganized (not sorted), you have no idea
    where an item might be. You must check each item one by one until
    you find it or reach the end.

Performance Summary:
- Best Case:    1 comparison  (item is first)
- Average Case: N/2 comparisons (item is in middle)
- Worst Case:   N comparisons (item is last or not found)

Where N = total number of items

Why can't we be smarter?
Linear search is the only option when data is unsorted.
If the receipt was alphabetically sorted, we could use binary search
and find items much faster.
""")