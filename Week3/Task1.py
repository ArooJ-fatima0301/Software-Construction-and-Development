def process_order(order, customer, inventory):
    if order:
        if customer:
            if customer.is_active:
                if order.is_valid:
                    if inventory.has_stock(order):
                        if customer.balance >= order.total:
                            process_payment(customer, order)
                            update_inventory(inventory, order)
                            send_confirmation(customer, order)
                            return True
    return False

#Refactored with guard clauses:
def process_order_refactored(order, customer, inventory):
    if not order:
        return False
    if not customer:
        return False
    if not customer.is_active:
        return False
    if not order.is_valid:
        return False
    if not inventory.has_stock(order):
        return False
    if customer.balance < order.total:
        return False

    process_payment(customer, order)
    update_inventory(inventory, order)
    send_confirmation(customer, order)
    return True

#Verify both behave the same (same test inputs):
from types import SimpleNamespace

calls = []

def process_payment(customer, order):
    calls.append("payment")

def update_inventory(inventory, order):
    calls.append("inventory")

def send_confirmation(customer, order):
    calls.append("confirmation")


def make_inventory(has_stock):
    return SimpleNamespace(has_stock=lambda order: has_stock)


def run(func, order, customer, inventory):
    calls.clear()
    result = func(order, customer, inventory)
    return result, list(calls)


good_order = SimpleNamespace(is_valid=True, total=100)
good_customer = SimpleNamespace(is_active=True, balance=500)

test_inputs = {
    "all good": (good_order, good_customer, make_inventory(True)),
    "no order": (None, good_customer, make_inventory(True)),
    "no customer": (good_order, None, make_inventory(True)),
    "inactive customer": (good_order, SimpleNamespace(is_active=False, balance=500), make_inventory(True)),
    "invalid order": (SimpleNamespace(is_valid=False, total=100), good_customer, make_inventory(True)),
    "no stock": (good_order, good_customer, make_inventory(False)),
    "balance too low": (good_order, SimpleNamespace(is_active=True, balance=50), make_inventory(True)),
    "balance equals total": (good_order, SimpleNamespace(is_active=True, balance=100), make_inventory(True)),
}

for name, args in test_inputs.items():
    original = run(process_order, *args)
    refactored = run(process_order_refactored, *args)
    assert original == refactored, f"Mismatch in case: {name}"
    print(f"{name}: {refactored}")

print("All cases match.")