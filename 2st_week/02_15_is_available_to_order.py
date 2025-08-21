# Q2. ✍️ 배달의 민족 배달 가능 여부
# Q. 배달의 민족 서버 개발자로 입사했다.
# 상점에서 현재 가능한 메뉴가 ["떡볶이", "만두", "오뎅", "사이다", "콜라"] 일 때, 유저가 ["오뎅", "콜라", "만두"] 를 주문했다.
# 그렇다면, 현재 주문 가능한 상태인지 여부를 반환하시오.
# menus = ["떡볶이", "만두", "오뎅", "사이다", "콜라"]
# orders = ["오뎅", "콜라", "만두"]
#
# 👏 여기서 잠깐! Tip
# 배열 정렬하는 방법
# 이분 탐색을 하기 위해서는 전제 조건이 정렬이라고 말씀드렸습니다.
# 정렬 하는 방법을 파이썬에서는 되게 간단하게 제공하고 있습니다!
# 정렬하고 싶은 배열 뒤에 .sort() 함수만 호출하시면 됩니다!
# >>> array = [4, 1, 6, 2]
# >>> array.sort()
# >>> array
# [1, 2, 4, 6]
#
# # 참고로 한글도 정렬이 됩니다!
# >>> korean_array = ["라", "가", "다", "나"]
# >>> korean_array.sort()
# >>> korean_array
# ['가', '나', '다', '라']

shop_menus = ["만두", "떡볶이", "오뎅", "사이다", "콜라"]
shop_orders = ["오뎅", "콜라", "만두"]


def is_available_to_order(menus, orders):
    # O(NlogN) * O(M) * O(logN) = O((N+M)*log(N))
    menus.sort()    # 메뉴의 길이가 N이라면 -> O(NlogN)이라는 시간복잡도가 필요함
    for order in orders:    # 오더의 길이가 M이라고 하다면 O(M)
        if not is_existing_target_number_binary(order, menus):  # O(logN)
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