from bst import BST, BSTIterator, bst_size, bst_height, bst_path_sum

TEST_VALS = [64, 32, 96, 16, 48, 80, 112, 8, 24, 56, 88, 104, 120]
GOOD_PATH_SUMS = [120, 136, 200, 328, 376, 392]

def main():
    bst = BST()
    for val in TEST_VALS:
        bst.insert(val)

    print(f"\n== BST size: {bst_size(bst)}")
    print(f"\n== BST height: {bst_height(bst)}")

    print("\n== Checking path sums the BST should contain:")
    for sum_val in GOOD_PATH_SUMS:
        print(f"  == {sum_val:3d}: ", end="")
        if bst_path_sum(sum_val,bst):
            print("all good")
        else:
            print("bst_path_sum() says NO when it should say YES")

    print("\n== Checking path sums the BST should NOT contain:")
    num_bad_sums = 0
    cur_good_sum = 0
    max_good_sum = GOOD_PATH_SUMS[-1]
    
    for i in range(0, max_good_sum, 4):
        if cur_good_sum < len(GOOD_PATH_SUMS) and i == GOOD_PATH_SUMS[cur_good_sum]:
            cur_good_sum += 1
        elif bst_path_sum(i,bst):
            num_bad_sums += 1
            print(f"  == {i:3d}: bst_path_sum() says YES when it should say NO")
            
    print(f"  == found {num_bad_sums} paths sums we shouldn't have found")

    iterator = BSTIterator(bst)
    print("\n== BST contents (should be in order):", end="")
    while iterator.has_next():
        val = iterator.next()
        print(f" {val:4d}", end="")
    print()

if __name__ == "__main__":
    main()
