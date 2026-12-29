#include <stdio.h>

int isPalindrome(int n);

int main(void) {
    int L, R;
    int count = 0;
    int first = 1;

    if (scanf("%d %d", &L, &R) != 2) {
        return 1;
    }

    printf("Palindromes:");

    for (int i = L; i <= R; i++) {
        if (isPalindrome(i)) {
            if (first) {
                printf("%d", i);
                first = 0;
            } else {
                printf(" %d", i);
            }
            count++;
        }
    }

    if (count == 0) {
        printf("none\n");
    } else {
        printf("\nCount: %d\n", count);
    }

    return 0;
}

int isPalindrome(int n) {
    if (n < 0) {
        return 0;
    }

    int original = n;
    long long reversed = 0;

    do {
        reversed = reversed * 10 + n % 10;
        n /= 10;
    } while (n > 0);

    return reversed == original;
}