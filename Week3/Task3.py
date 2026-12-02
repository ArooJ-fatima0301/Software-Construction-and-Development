def check_access(user, resource):
    if user:
        if user.active:
            if resource:
                if user.role == "admin":
                    return True
                else:
                    if resource.owner_id == user.id:
                        return True
                    else:
                        if resource.public:
                            return True
    return False

#Refactored (guard clauses, same behavior):
def check_access(user, resource):
    if not user:
        return False
    if not user.active:
        return False
    if not resource:
        return False

    if user.role == "admin":
        return True
    if resource.owner_id == user.id:
        return True
    return bool(resource.public)

#Optional: named rules with a helper function:
def check_access(user, resource):
    if not user or not user.active or not resource:
        return False

    is_admin = user.role == "admin"
    is_owner = resource.owner_id == user.id
    is_public = bool(resource.public)

    return is_admin or is_owner or is_public

#Quick behavior check against the original:
from types import SimpleNamespace
from itertools import product

def original(user, resource):
    if user:
        if user.active:
            if resource:
                if user.role == "admin":
                    return True
                else:
                    if resource.owner_id == user.id:
                        return True
                    else:
                        if resource.public:
                            return True
    return False

users = [
    None,
    SimpleNamespace(active=False, role="admin", id=1),
    SimpleNamespace(active=True, role="admin", id=1),
    SimpleNamespace(active=True, role="staff", id=1),
    SimpleNamespace(active=True, role="staff", id=2),
]
resources = [
    None,
    SimpleNamespace(owner_id=1, public=False),
    SimpleNamespace(owner_id=1, public=True),
    SimpleNamespace(owner_id=3, public=False),
    SimpleNamespace(owner_id=3, public=True),
]

for user, resource in product(users, resources):
    assert original(user, resource) == check_access(user, resource)

print("Refactored check_access matches the original on all cases.")

#Guided example check
from types import SimpleNamespace

def original_shipping(order, customer):
    if customer:
        if customer.is_premium:
            if order.total >= 5000:
                return 0
            else:
                return 100
        else:
            if order.total >= 5000:
                return 200
            else:
                return 400
    else:
        return 400

def calculate_shipping(order, customer):
    if not customer:
        return 400

    if customer.is_premium and order.total >= 5000:
        return 0

    if customer.is_premium:
        return 100

    if order.total >= 5000:
        return 200

    return 400

for customer in [None, SimpleNamespace(is_premium=True), SimpleNamespace(is_premium=False)]:
    for total in [0, 4999, 5000, 6000]:
        order = SimpleNamespace(total=total)
        assert original_shipping(order, customer) == calculate_shipping(order, customer)

print("All shipping cases match.")
