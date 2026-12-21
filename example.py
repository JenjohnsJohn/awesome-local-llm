def weight_bytes(parameters, bits):
    if parameters < 0 or bits < 1:
        return None
    return (parameters * bits + 7) // 8


if __name__ == "__main__":
    assert weight_bytes(3,4) == 2
    assert weight_bytes(1000,16) == 2000
    assert weight_bytes(4,0) is None
    print("All examples passed")
