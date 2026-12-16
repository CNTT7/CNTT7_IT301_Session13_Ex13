"""Phát hiện yêu cầu đặt xe bị gửi lặp trên ứng dụng Xanh SM."""


def normalize(request):
    """Có sẵn. Yêu cầu chuẩn: bỏ khoảng trắng hai đầu, chữ in hoa."""
    return request.strip().upper()


def first_repeat_v1(requests):
    """Giải pháp 1: cặp (vị trí lần đầu, vị trí lặp) của yêu cầu lặp sớm nhất (vị trí đếm từ 1), không có thì None."""
    # Cách làm cặp đôi: duyệt từng vị trí lặp và so với mọi yêu cầu đứng trước.
    # Thời gian O(n^2), bộ nhớ phụ O(1).
    for repeat_index in range(1, len(requests)):
        repeat_request = normalize(requests[repeat_index])
        for first_index in range(repeat_index):
            if repeat_request == normalize(requests[first_index]):
                return (first_index + 1, repeat_index + 1)
    return None


def first_repeat_v2(requests):
    """Giải pháp 2: cùng kết quả với giải pháp 1."""
    # Bảng băm: ghi vị trí lần đầu của từng yêu cầu đã chuẩn hóa.
    # Thời gian trung bình O(n), bộ nhớ phụ O(n).
    positions = {}
    for index, request in enumerate(requests, start=1):
        normalized = normalize(request)
        if normalized in positions:
            return (positions[normalized], index)
        positions[normalized] = index
    return None


def repeat_message(requests):
    """Dòng thông báo cho nhóm hỗ trợ."""
    repeat = first_repeat_v2(requests)
    if repeat is None:
        return "Không có yêu cầu lặp trong %d yêu cầu." % len(requests)
    first_index, repeat_index = repeat
    normalized = normalize(requests[repeat_index - 1])
    return "Yêu cầu thứ %d (%s) lặp lại yêu cầu thứ %d." % (
        repeat_index, normalized, first_index
    )


if __name__ == "__main__":
    requests = ["KH001>NOIBAI", "KH002>HOANKIEM", "KH003>MYDINH", "kh002>hoankiem ", "KH001>NOIBAI"]
    print(first_repeat_v1(requests), first_repeat_v2(requests))
    print(repeat_message(requests))
    print(repeat_message(["KH001>NOIBAI", "KH001>MYDINH", "KH002>NOIBAI"]))
    print(repeat_message([]))
    big = ["KH%06d>Q1" % i for i in range(200000)] + ["kh000123>q1"]
    print(repeat_message(big))
