#Edward's Birthday It is Edward's birthday today. His friends have bought him a huge circular cake. Edward wants to find out the maximum number of pieces he can get by making exactly straight vertical cuts on the cake. Your task is to write a function that returns the maximum number of pieces that can be obtained by making N number of cuts. Note: Since the answer can be quite large, modulo it by 1000000007. Input Specification: input1: An integer N denoting the number of cuts Output Specification: Return the maximum number of pieces that can be obtained by making N cuts on the cake. Example 1: input1: 1 Output: 2


def max_cake_pieces(n):
    MOD = 1000000007
    max_pieces = (n * n + n + 2) // 2
    return max_pieces % MOD
# Example
n = int(input("Enter the number of cuts: "))
print("Maximum number of pieces:", max_cake_pieces(n))