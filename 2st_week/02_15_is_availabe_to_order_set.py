shop_menus = ["만두", "떡볶이", "오뎅", "사이다", "콜라"]
shop_orders = ["오뎅", "콜라", "만두"]


def is_available_to_order(menus, orders):   # 이 문제는 그냥 특정한 문자열이 배열에 존재하는지만!! 확인하면 됩니다.
# [1,2,3,1,2,3,3,2,1] -> [1,2,3] 엄청나게 긴 배열이 있다고 하더라도 중복되지 않는 것만 남겨주는 것이 바로 집합이라는 자료구조입니다.
    # O(N) + O(M) * O(1) = O(N+M)

    menus_set = set(menus)  # 이러한 집합을 set(menus)를 사용하면 됩니다. O(N)
    for order in orders:    # M -> O(M)
        if order not in menus_set:  # 시간복잡도가 O(1)만큼밖에, 걸리지 않습니다.
            return False
    return True

# 특정 원소가 배열에 포함되어 있는지 확인하기 위해서 이진 탐색을 사용합니다.
def is_existing_target_number_binary(target, array):
    find_count = 0
    current_min = 0
    current_max = len(array) - 1
    current_guess = (current_min + current_max) // 2

    while current_min <= current_max:
        find_count += 1
        if array[current_guess] == target:
            print(find_count)
            return True
        elif array[current_guess] < target:
            current_min = current_guess + 1
        else: # array[current_guess] > target
            current_max = current_guess - 1
        current_guess = (current_min + current_max) // 2

    return False

result = is_available_to_order(shop_menus, shop_orders)
print(result)