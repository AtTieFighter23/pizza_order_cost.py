# Problem-solving process:
# 1. Understand: total cost = base price + toppings + delivery fee
# 2. Plan: prompt for size/toppings/miles -> look up base price ->
#    add $1/topping -> add delivery fee ($2 for first 5mi, $1/mi after) -> sum
# 3. Implement: see functions below
# 4. Test: verified pickup (0mi), no toppings, and large+many toppings+long distance

# --- Pricing rules ---
SMALL_PIZZA_PRICE = 8
LARGE_PIZZA_PRICE = 12
PRICE_PER_TOPPING = 1
BASE_DELIVERY_FEE = 2      # covers the first 5 miles
BASE_DELIVERY_MILES = 5
PRICE_PER_EXTRA_MILE = 1


def get_base_price(size):
    """Return the base price for a pizza size, or None if invalid."""
    size = size.strip().lower()
    if size == "small":
        return SMALL_PIZZA_PRICE
    elif size == "large":
        return LARGE_PIZZA_PRICE
    else:
        return None


def calculate_topping_cost(num_toppings):
    """Return total cost of toppings."""
    return num_toppings * PRICE_PER_TOPPING


def calculate_delivery_fee(miles):
    """Return delivery fee. 0 miles (pickup) means no fee at all."""
    if miles <= 0:
        return 0
    elif miles <= BASE_DELIVERY_MILES:
        return BASE_DELIVERY_FEE
    else:
        extra_miles = miles - BASE_DELIVERY_MILES
        return BASE_DELIVERY_FEE + (extra_miles * PRICE_PER_EXTRA_MILE)


def main():
    # --- Gather user input ---
    size = input("Enter pizza size (small/large): ")
    num_toppings = int(input("Enter number of toppings: "))
    miles = float(input("Enter delivery distance in miles (0 for pickup): "))

    # --- Calculate base cost ---
    base_price = get_base_price(size)
    if base_price is None:
        print("Invalid pizza size. Please enter 'small' or 'large'.")
        return

    # --- Calculate toppings and delivery costs ---
    topping_cost = calculate_topping_cost(num_toppings)
    delivery_fee = calculate_delivery_fee(miles)

    # --- Total cost ---
    total_cost = base_price + topping_cost + delivery_fee

    # --- Display result ---
    print(f"\nOrder Summary:")
    print(f"  {size.capitalize()} pizza base price: ${base_price:.2f}")
    print(f"  Toppings ({num_toppings}): ${topping_cost:.2f}")
    print(f"  Delivery fee ({miles} miles): ${delivery_fee:.2f}")
    print(f"Total cost: ${total_cost:.2f}")


if __name__ == "__main__":
    main()